# src/models/blip2_module.py
from transformers import Blip2Processor, Blip2ForConditionalGeneration
import torch
from PIL import Image

class BLIP2Wrapper:
    def __init__(self, model_name='Salesforce/blip2-opt-2.7b', device=None):
        self.device = device or ('cuda' if torch.cuda.is_available() else 'cpu')
        # for quick POC you might use 'Salesforce/blip2-flan-t5-xl' or smaller
        self.processor = Blip2Processor.from_pretrained(model_name)
        self.model = Blip2ForConditionalGeneration.from_pretrained(model_name).to(self.device)
        self.model.eval()

    def caption(self, pil_image: Image.Image, prompt: str = "Describe this image:"):
        inputs = self.processor(images=pil_image, text=prompt, return_tensors="pt").to(self.device)
        gen = self.model.generate(**inputs, max_new_tokens=64)
        out = self.processor.batch_decode(gen, skip_special_tokens=True)[0]
        return out

