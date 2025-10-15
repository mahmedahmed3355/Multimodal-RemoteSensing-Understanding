from src.models.geoclip_module import GeoCLIP
from src.models.blip2_module import BLIP2
from src.models.multimodal_fusion import FusionModule
from src.models.evaluator import Evaluator




def run_inference(sample, device='cpu'):
geoclip = GeoCLIP(device=device)
blip = BLIP2(device=device)
fusion = FusionModule()


img = sample['image']
img_emb = geoclip.encode_image(img)
caption = blip.caption(img)
txt_emb = geoclip.encode_texts([caption])
score = Evaluator.similarity_score(img_emb, txt_emb)
return {"caption": caption, "score": score}
