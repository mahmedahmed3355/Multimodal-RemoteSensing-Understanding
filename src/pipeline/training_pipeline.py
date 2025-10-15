# src/pipeline/training_pipeline.py
from src.utils.config_loader import load_config
from src.data.dataset_loader import load_jsonl
from src.models.geoclip_module import GeoCLIP
from src.models.blip2_module import BLIP2Wrapper
from src.models.multimodal_fusion import FusionModule
from src.utils.logger import setup_logger
from pathlib import Path
import numpy as np

logger = setup_logger('training_pipeline')

def run_feature_extraction(config_path: str, data_path: str, limit: int = 100):
    cfg = load_config(config_path)
    model_cfg = cfg.get('model', {})
    logger.info("Loading dataset...")
    data = load_jsonl(data_path)
    if len(data) == 0:
        logger.warning("No data found.")
        return []

    device = model_cfg.get('device', None)
    geoclip = GeoCLIP(device=device)
    blip = BLIP2Wrapper(device=device)
    fusion = FusionModule(method=model_cfg.get('fusion_method', 'concat'))

    outputs = []
    for i, item in enumerate(data[:limit]):
        img_path = item.get('image_path')
        text = item.get('caption', item.get('text', ''))
        try:
            from PIL import Image
            img = Image.open(img_path).convert('RGB')
            img_emb = geoclip.encode_image(img)        # (1,D1)
            txt_emb = geoclip.encode_texts([text])     # (1,D1) using same CLIP text encoder
            fused = fusion.fuse(img_emb, txt_emb)      # (1, D1+D2)
            outputs.append({
                "id": item.get('id'),
                "image_path": img_path,
                "caption": text,
                "fused_dim": fused.shape[1]
            })
        except Exception as e:
            logger.exception("Failed sample %s: %s", item.get('id'), str(e))
    logger.info("Done feature extraction for %d samples", len(outputs))
    return outputs

