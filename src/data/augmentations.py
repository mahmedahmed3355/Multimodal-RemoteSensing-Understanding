# src/data/augmentations.py
import albumentations as A
from albumentations.pytorch import ToTensorV2
import numpy as np
from PIL import Image

def get_train_augmentations(image_size=224):
    return A.Compose([
        A.RandomResizedCrop(image_size, image_size, scale=(0.6,1.0)),
        A.HorizontalFlip(p=0.5),
        A.Rotate(limit=30, p=0.3),
        A.RandomBrightnessContrast(p=0.3),
        A.Normalize(),  # mean/std default (0,1) for torch later
    ])

def apply_augmentations(np_img: np.ndarray, transform: A.Compose):
    """np_img: HxWxC float or uint8"""
    if np_img.dtype != 'uint8':
        np_img = np_img.astype('uint8')
    res = transform(image=np_img)
    img = res['image']
    # convert to HWC float32 0..1 for downstream if needed
    if isinstance(img, np.ndarray):
        img = img.astype('float32') / 255.0
    return img

# helper to load PIL image and apply augmentation
def augment_pil(pil_img, transform):
    np_img = np.array(pil_img)
    out = apply_augmentations(np_img, transform)
    return Image.fromarray((out*255).astype('uint8'))

