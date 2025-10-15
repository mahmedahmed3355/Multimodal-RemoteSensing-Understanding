import os
import requests
from pathlib import Path

def download_satellite_data(destination="data/raw/"):
    os.makedirs(destination, exist_ok=True)
    urls = [
        "https://example.com/satellite_image_1.tif",
        "https://example.com/satellite_image_2.tif"
    ]
    
    for url in urls:
        filename = Path(destination) / Path(url).name
        print(f"Downloading {url} ...")
        response = requests.get(url)
        with open(filename, "wb") as f:
            f.write(response.content)
    print("✅ Satellite data downloaded successfully!")

if __name__ == "__main__":
    download_satellite_data()

