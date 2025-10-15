# src/models/geoclip_module.py
from typing import List, Union
import torch
from PIL import Image
import numpy as np
from open_clip import create_model, tokenize
from torchvision import transforms

class GeoCLIP:
    def __init__(self, model_name='ViT-B-32', pretrained='openai', device=None):
        self.device = device or ('cuda' if torch.cuda.is_available() else 'cpu')
        self.model, _, self.preprocess = create_model(model_name, pretrained=pretrained)
        self.model.to(self.device).eval()

        # if open_clip returns preprocess use it, else build one
        if self.preprocess is None:
            self.transform = transforms.Compose([
                transforms.Resize(224),
                transforms.CenterCrop(224),
                transforms.ToTensor(),
                transforms.Normalize((0.48145466, 0.4578275, 0.40821073),
                                     (0.26862954, 0.26130258, 0.27577711))
            ])
        else:
            # open-clip preprocess is a torchvision transform
            self.transform = self.preprocess

    def encode_image(self, pil_image: Image.Image) -> np.ndarray:
        x = self.transform(pil_image).unsqueeze(0).to(self.device)
        with torch.no_grad():
            img_emb = self.model.encode_image(x)
            img_emb = img_emb / img_emb.norm(dim=-1, keepdim=True)
        return img_emb.cpu().numpy()

    def encode_texts(self, texts: List[str]) -> np.ndarray:
        tokens = tokenize(texts)
        tokens = tokens.to(self.device)
        with torch.no_grad():
            txt_emb = self.model.encode_text(tokens)
            txt_emb = txt_emb / txt_emb.norm(dim=-1, keepdim=True)
        return txt_emb.cpu().numpy()

