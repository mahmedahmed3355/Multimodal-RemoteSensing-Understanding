# src/models/multimodal_fusion.py
import numpy as np

class FusionModule:
    def __init__(self, method: str = 'concat'):
        self.method = method

    def fuse(self, img_emb: np.ndarray, txt_emb: np.ndarray):
        """
        img_emb: (1, D1) numpy
        txt_emb: (1, D2) numpy
        returns fused vector (1, D)
        """
        if img_emb.ndim == 1:
            img_emb = img_emb.reshape(1, -1)
        if txt_emb.ndim == 1:
            txt_emb = txt_emb.reshape(1, -1)

        if self.method == 'concat':
            return np.concatenate([img_emb, txt_emb], axis=1)
        elif self.method == 'dot':
            # return scalar similarity as 1-dim feature
            sim = (img_emb * txt_emb).sum(axis=1, keepdims=True)
            return sim
        else:
            return np.concatenate([img_emb, txt_emb], axis=1)

