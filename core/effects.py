import cv2
import numpy as np

def apply_chromatic_aberration(frame, shift=8): # Increased shift
    b, g, r = frame[:, :, 0], frame[:, :, 1], frame[:, :, 2]
    r = np.roll(r, shift, axis=1)
    b = np.roll(b, -shift, axis=1)
    return np.stack([b, g, r], axis=2)

def apply_exposure_spike(frame, factor=1.8): # Brighter spike
    hsv = cv2.cvtColor(frame, cv2.COLOR_RGB2HSV).astype("float64")
    hsv[:, :, 2] = np.clip(hsv[:, :, 2] * factor, 0, 255)
    return cv2.cvtColor(hsv.astype("uint8"), cv2.COLOR_HSV2RGB)

def apply_glitch(frame, intensity=25): # More aggressive glitch
    h, w, _ = frame.shape
    new_frame = frame.copy()
    for _ in range(8):
        y = np.random.randint(0, h)
        shift = np.random.randint(-intensity, intensity)
        new_frame[y:y+15, :] = np.roll(new_frame[y:y+15, :], shift, axis=1)
    return new_frame

def apply_golden_hour(frame):
    """Strong warm, orange/golden sunlight."""
    frame = frame.astype(float)
    frame[:, :, 0] *= 1.4 # High Red
    frame[:, :, 1] *= 1.2 # Mid Green
    frame[:, :, 2] *= 0.6 # Low Blue (More yellow/orange)
    return np.clip(frame, 0, 255).astype(np.uint8)

def apply_cyberpunk(frame):
    """Vibrant Neon Pink and Cyan."""
    frame = frame.astype(float)
    frame[:, :, 0] *= 1.6 # High Pinks
    frame[:, :, 2] *= 1.8 # High Cyans
    return np.clip(frame, 0, 255).astype(np.uint8)

def apply_deep_noir(frame):
    """Dramatic High-Contrast B&W."""
    gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
    # Apply CLAHE for local contrast enhancement
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    gray = clahe.apply(gray)
    return cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)

def apply_retro_vhs(frame):
    """Heavy VHS look with scanlines."""
    h, w, _ = frame.shape
    frame = cv2.GaussianBlur(frame, (5, 5), 0)
    # Stronger Scanlines
    frame[::3, :, :] = (frame[::3, :, :].astype(float) * 0.6).astype(np.uint8)
    noise = np.random.randint(0, 40, (h, w, 3), dtype=np.uint8)
    return cv2.addWeighted(frame, 0.8, noise, 0.2, 0)

def apply_emerald_lake(frame):
    """Deep Cinematic Teal."""
    frame = frame.astype(float)
    frame[:, :, 1] *= 1.4 # Strong Green
    frame[:, :, 2] *= 1.3 # Strong Blue
    frame[:, :, 0] *= 0.8 # Lower Red
    return np.clip(frame, 0, 255).astype(np.uint8)
