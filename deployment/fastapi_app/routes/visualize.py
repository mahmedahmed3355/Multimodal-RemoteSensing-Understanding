import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

def visualize_results(image_path, prediction_mask=None, save_path=None):
    image = np.array(Image.open(image_path))
    plt.figure(figsize=(8, 8))
    plt.imshow(image)
    
    if prediction_mask is not None:
        plt.imshow(prediction_mask, alpha=0.5, cmap='jet')
    
    plt.axis('off')
    if save_path:
        plt.savefig(save_path)
        print(f"✅ Visualization saved at {save_path}")
    else:
        plt.show()

if __name__ == "__main__":
    visualize_results("data/samples/sample1.tif")

