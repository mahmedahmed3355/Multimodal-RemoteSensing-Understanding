# src/data/preprocess.py
from pathlib import Path
import numpy as np
from PIL import Image
import rasterio
import os

def read_multiband_tif(path: str, bands: list = [1,2,3]):
    """
    Read a multiband tif and return HxWxC numpy array (float32).
    bands: list of 1-based band indices to read.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"{path} not found")
    with rasterio.open(str(path)) as ds:
        arrs = []
        for b in bands:
            try:
                arr = ds.read(b).astype('float32')
            except Exception:
                arr = np.zeros((ds.height, ds.width), dtype='float32')
            arrs.append(arr)
        img = np.stack(arrs, axis=-1)  # H,W,C
    return img

def normalize_uint8(np_img):
    """Scale to 0-255 uint8 after min-max per-channel normalization"""
    img = np_img.astype('float32')
    out = np.zeros_like(img)
    for c in range(img.shape[-1]):
        ch = img[..., c]
        low, high = ch.min(), ch.max()
        if high - low < 1e-6:
            out[..., c] = 0
        else:
            out[..., c] = (ch - low) / (high - low)
    out = (out * 255.0).astype('uint8')
    return out

def save_rgb_preview(np_img, out_path: str):
    """
    Save first 3 channels as an RGB preview after normalization.
    """
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if np_img.ndim == 2:
        im = Image.fromarray(np_img.astype('uint8'))
    else:
        arr = normalize_uint8(np_img[..., :3])
        im = Image.fromarray(arr)
    im.save(str(out_path))

def convert_tif_to_jpeg_preview(tif_path: str, out_jpg: str, bands=[1,2,3]):
    img = read_multiband_tif(tif_path, bands=bands)
    save_rgb_preview(img, out_jpg)
    return out_jpg

