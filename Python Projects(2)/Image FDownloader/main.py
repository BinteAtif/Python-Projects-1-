import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

# Real URL with images
url = "https://unsplash.com/s/photos/cars"  # Page with nature images

# Folder to save images
folder_name = "downloaded_images"
os.makedirs(folder_name, exist_ok=True)

# Get the HTML content
response = requests.get(url)
if response.status_code != 200:
    print(f"Failed to access {url}")
    exit()

soup = BeautifulSoup(response.text, "html.parser")

# Find all image tags
img_tags = soup.find_all("img")
print(f"Found {len(img_tags)} images.")

for img in img_tags:
    img_url = img.get("src")
    if not img_url:
        continue

    # Handle relative URLs
    img_url = urljoin(url, img_url)

    # Get the image file name
    parsed_url = urlparse(img_url)
    img_name = os.path.basename(parsed_url.path)
    if not img_name:
        continue

    # Download the image
    try:
        img_data = requests.get(img_url).content
        with open(os.path.join(folder_name, img_name), "wb") as f:
            f.write(img_data)
        print(f"Downloaded {img_name}")
    except Exception as e:
        print(f"Failed to download {img_url}: {e}")

print("All images downloaded.")
