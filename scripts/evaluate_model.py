import torch
import clip
from PIL import Image

def evaluate_clip_embeddings(image_path, text_queries):
    model, preprocess = clip.load("ViT-B/32", device="cuda" if torch.cuda.is_available() else "cpu")
    
    image = preprocess(Image.open(image_path)).unsqueeze(0)
    text = clip.tokenize(text_queries)
    
    with torch.no_grad():
        image_features = model.encode_image(image)
        text_features = model.encode_text(text)
        similarity = (100.0 * image_features @ text_features.T).softmax(dim=-1)
    
    results = {query: float(similarity[0][i]) for i, query in enumerate(text_queries)}
    print("🔍 CLIP similarity scores:")
    for k, v in results.items():
        print(f"   {k}: {v:.4f}")
    return results

if __name__ == "__main__":
    evaluate_clip_embeddings("data/samples/sample1.tif", ["urban area", "forest", "water"])

