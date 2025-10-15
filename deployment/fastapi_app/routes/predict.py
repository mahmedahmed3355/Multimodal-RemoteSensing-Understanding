from fastapi import APIRouter, UploadFile, File
from PIL import Image
import torch
from transformers import CLIPProcessor, CLIPModel
import io

router = APIRouter()

# Load model once on startup
print("🔹 Loading CLIP model...")
clip_model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
clip_processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")
device = "cuda" if torch.cuda.is_available() else "cpu"
clip_model.to(device)

@router.post("/")
async def predict_image(file: UploadFile = File(...), query: str = "satellite terrain analysis"):
    """Predict semantic meaning from satellite image using CLIP."""
    try:
        image_bytes = await file.read()
        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")

        # Prepare inputs
        inputs = clip_processor(
            text=[query],
            images=image,
            return_tensors="pt",
            padding=True
        ).to(device)

        # Run inference
        outputs = clip_model(**inputs)
        logits_per_image = outputs.logits_per_image
        probs = logits_per_image.softmax(dim=1).cpu().detach().numpy().tolist()

        return {
            "filename": file.filename,
            "query": query,
            "probabilities": probs,
            "status": "success"
        }

    except Exception as e:
        return {"error": str(e), "status": "failed"}

