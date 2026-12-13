"""Optical-flow in-betweens for a cut between two similar poses (DIS flow, both directions)."""
import cv2, numpy as np

def inbetweens(a, b, n):
    ga, gb = (cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (a, b))
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    fab = dis.calc(ga, gb, None); fba = dis.calc(gb, ga, None)
    h, w = ga.shape
    gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    out = []
    for k in range(1, n + 1):
        t = k / (n + 1)
        wa = cv2.remap(a, gx - t * fba[..., 0], gy - t * fba[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        wb = cv2.remap(b, gx - (1 - t) * fab[..., 0], gy - (1 - t) * fab[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        out.append(cv2.addWeighted(wa, 1 - t, wb, t, 0))
    return out


def at(a, b, t, dis=None):
    """One in-between at fraction t (0..1) of the way from a to b; for neighbouring frames."""
    if t < 1e-3: return a
    if t > 1 - 1e-3: return b
    ga, gb = (cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (a, b))
    dis = dis or cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    fab = dis.calc(ga, gb, None); fba = dis.calc(gb, ga, None)
    h, w = ga.shape
    gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    wa = cv2.remap(a, gx - t * fba[..., 0], gy - t * fba[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    wb = cv2.remap(b, gx - (1 - t) * fab[..., 0], gy - (1 - t) * fab[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(wa, 1 - t, wb, t, 0)


def retime(frames, n_out, cyclic=False):
    """Resample a clip to n_out frames (faster if n_out < len) with optical-flow in-betweens."""
    n = len(frames); out = []
    span = n if cyclic else n - 1
    for k in range(n_out):
        x = k * span / (n_out if cyclic else n_out - 1)
        i = int(np.floor(x)); t = x - i
        a = frames[i % n]; b = frames[(i + 1) % n] if (cyclic or i + 1 < n) else frames[i]
        out.append(at(a, b, t))
    return out
