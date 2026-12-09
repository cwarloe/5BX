"""Repeat a selected take with motion-matched overlaps at quiet poses."""

import argparse
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates

from photo_motion.video_qa import file_sha256
from .video_finish import probe


def resize(channel, shape):
    return np.asarray(Image.fromarray(channel).resize(shape[::-1], Image.Resampling.BILINEAR))


def gray(frame):
    luminance = np.asarray(Image.fromarray(frame).convert("L"), dtype=np.float32) / 255
    return gaussian_filter(luminance, .55)


def motion_field(first, second):
    """Estimate small local displacements from coarse to fine."""
    for divisor in (4, 2, 1):
        shape = tuple(size // divisor for size in first.shape)
        a, b = resize(first, shape), resize(second, shape)
        y, x = np.indices(shape, dtype=np.float32)
        if divisor == 4:
            u, v = np.zeros(shape, np.float32), np.zeros(shape, np.float32)
        else:
            u, v = resize(u, shape) * 2, resize(v, shape) * 2
        gy, gx = np.gradient(b)
        for _ in range(8):
            coordinates = [y + v, x + u]
            error = a - map_coordinates(b, coordinates, order=1, mode="nearest")
            ix = map_coordinates(gx, coordinates, order=1, mode="nearest")
            iy = map_coordinates(gy, coordinates, order=1, mode="nearest")
            weight = .05 / np.sqrt(error * error + .05 ** 2)

            # Regularization keeps untextured regions from driving the warp.
            xx = gaussian_filter(weight * ix * ix, 3.6) + .00013
            yy = gaussian_filter(weight * iy * iy, 3.6) + .00013
            xy = gaussian_filter(weight * ix * iy, 3.6)
            xt = gaussian_filter(weight * ix * error, 3.6)
            yt = gaussian_filter(weight * iy * error, 3.6)
            determinant = xx * yy - xy * xy
            du = np.clip((yy * xt - xy * yt) / determinant, -.85, .85)
            dv = np.clip((xx * yt - xy * xt) / determinant, -.85, .85)
            u = gaussian_filter(np.clip(u + du, -14 / divisor, 14 / divisor), 1.0)
            v = gaussian_filter(np.clip(v + dv, -14 / divisor, 14 / divisor), 1.0)
    return u, v


def warp(frame, source_gray, destination_gray, fraction):
    shape = frame.shape[:2]
    y, x = np.indices(shape, dtype=np.float32)
    u, v = motion_field(source_gray, destination_gray)
    u, v = resize(u, shape) * 2, resize(v, shape) * 2
    source_y, source_x = y, x
    for _ in range(3):
        coordinates = [source_y, source_x]
        source_y = y - fraction * map_coordinates(v, coordinates, order=1, mode="nearest")
        source_x = x - fraction * map_coordinates(u, coordinates, order=1, mode="nearest")
    return np.stack([
        map_coordinates(channel.astype(np.float32), [source_y, source_x], order=1, mode="nearest")
        for channel in np.moveaxis(frame, -1, 0)
    ], axis=2)


def blend_frame(first, second, time, columns):
    """Interpolate a matched pose and keep the exact source at either end."""
    if time == 0:
        return first
    if time == 1:
        return second
    fraction = time * time * (3 - 2 * time)
    left, right = columns
    a, b = first[:, left:right].copy(), second[:, left:right].copy()
    small = tuple(size // 2 for size in a.shape[:2])
    a_gray, b_gray = (resize(gray(frame), small) for frame in (a, b))
    warped = (
        (1 - fraction) * warp(a, a_gray, b_gray, fraction)
        + fraction * warp(b, b_gray, a_gray, 1 - fraction)
    )
    result = np.rint((1 - fraction) * first.astype(np.float32) + fraction * second).astype(np.uint8)
    edges = np.arange(right - left)
    feather = np.clip(np.minimum(edges, edges[::-1]) / 24, 0, 1)[None, :, None]
    blended = feather * warped + (1 - feather) * result[:, left:right]
    result[:, left:right] = np.rint(blended).clip(0, 255).astype(np.uint8)
    return result


def loop_parts(frames, overlap, repeat, opening, closing, columns):
    """Yield the selected take and its overlap, without duplicating overlapped frames."""
    join = [
        blend_frame(a, b, i / (overlap - 1), columns)
        for i, (a, b) in enumerate(zip(frames[-overlap:], frames[:overlap]))
    ]
    stop = len(frames) - overlap
    yield frames[opening:stop]
    for i in range(1, repeat):
        yield join
        yield frames[overlap:closing + 1 if i == repeat - 1 else stop]


def render(args):
    source = args.source.resolve(strict=True)
    output = args.output.resolve()
    if output.exists():
        raise ValueError(f"output already exists: {output}")
    if output.suffix.lower() != ".mp4":
        raise ValueError("output must end in .mp4")
    digest = file_sha256(source)
    if args.source_sha256 and digest != args.source_sha256.lower():
        raise ValueError("source SHA-256 does not match")

    start, end = args.section
    overlap, repeat = args.overlap, args.repeat
    opening = start if args.opening_frame is None else args.opening_frame
    closing = end if args.closing_frame is None else args.closing_frame
    if start < 0 or overlap < 2 or end - start + 1 <= 2 * overlap or repeat < 2:
        raise ValueError("choose a nonnegative section, at least two repeats, and room for both overlaps")
    if not start <= opening <= end - overlap or not start + overlap <= closing <= end:
        raise ValueError("opening and closing must preserve the body of the selected take")

    width, height, fps = probe(str(source))
    columns = args.columns if args.columns is not None else (0, width)
    left, right = columns
    if not (0 <= left < right <= width and right - left >= 32 and height >= 32):
        raise ValueError("the blend columns must be within the source and at least 32 pixels wide")
    if width % 2 or height % 2 or fps <= 0:
        raise ValueError("use an even-dimension, constant-frame-rate source")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temporary:
        raw = Path(temporary) / "frames.rgb"
        rendered = Path(temporary) / "render.mp4"
        subprocess.run([
            "ffmpeg", "-v", "error", "-y", "-i", str(source), "-map", "0:v:0",
            "-vf", f"trim=start_frame={start}:end_frame={end + 1}", "-fps_mode", "passthrough",
            "-pix_fmt", "rgb24", "-f", "rawvideo", str(raw),
        ], check=True)
        frame_count = end - start + 1
        if raw.stat().st_size != frame_count * width * height * 3:
            raise ValueError("decoded frame count or dimensions differ from the requested section")
        written = 0
        with raw.open("rb") as stream:
            frames = np.memmap(stream, dtype=np.uint8, mode="r", shape=(frame_count, height, width, 3))
            parts = loop_parts(frames, overlap, repeat, opening - start, closing - start, columns)
            command = [
                "ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pixel_format", "rgb24",
                "-video_size", f"{width}x{height}", "-framerate", str(fps), "-i", "pipe:0",
                "-an", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-threads", "4",
                "-vf", "scale=out_color_matrix=bt709", "-pix_fmt", "yuv420p",
                "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                "-movflags", "+faststart", str(rendered),
            ]
            with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
                with encoder.stdin:
                    for part in parts:
                        for frame in part:
                            encoder.stdin.write(frame.tobytes())
                            written += 1
                if encoder.wait():
                    raise RuntimeError("ffmpeg did not complete the render")
            del parts, frames

        # The output is written only after a complete render. An existing file is never replaced.
        with output.open("xb") as destination:
            try:
                with rendered.open("rb") as payload:
                    shutil.copyfileobj(payload, destination)
                destination.flush()
            except OSError:
                destination.close()
                output.unlink()
                raise

    print(f"Source SHA-256: {digest}")
    print(f"Output SHA-256: {file_sha256(output)}")
    print(f"{written} frames at {fps:g} fps ({written / fps:.3f} seconds)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--section", nargs=2, type=int, required=True, metavar=("START", "END"))
    parser.add_argument("--overlap", type=int, required=True, help="number of matched frames at each join")
    parser.add_argument("--repeat", type=int, required=True, help="number of times to use the take")
    parser.add_argument("--opening-frame", type=int, help="first source frame of the opening take")
    parser.add_argument("--closing-frame", type=int, help="last source frame of the closing take")
    parser.add_argument("--columns", nargs=2, type=int, metavar=("LEFT", "RIGHT"),
                        help="limit warping to columns LEFT through RIGHT minus one")
    parser.add_argument("--source-sha256", help="require an exact original file hash")
    try:
        render(parser.parse_args())
    except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
