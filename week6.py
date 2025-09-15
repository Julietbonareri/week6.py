import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url, content=None):
    
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    if not filename:
        
        if content:
            hash_digest = hashlib.md5(content).hexdigest()[:10]
            filename = f"downloaded_{hash_digest}.jpg"
        else:
            filename = "downloaded_image.jpg"

    return filename

def download_image(https://www.pexels.com/photo/aerial-view-of-marsa-matruh-s-pristine-beach-33696503/, downloaded_hashes):
  
    try:
        response = requests.get(https://www.pexels.com/photo/aerial-view-of-marsa-matruh-s-pristine-beach-33696503/, timeout=10, headers={"User-Agent": "UbuntuFetcher/1.0"})
        response.raise_for_status()  # Raise for HTTP errors

       
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: {url} (Not an image, got {content_type})")
            return

        # Check for duplicates using hash of content
        file_hash = hashlib.md5(response.content).hexdigest()
        if file_hash in downloaded_hashes:
            print(f"✗ Duplicate skipped: {url}")
            return
        downloaded_hashes.add(file_hash)

        
        filename = get_filename_from_url(url, response.content)
        filepath = os.path.join("Fetched_Images", filename)

       
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error fetching {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred with {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    
    urls = input("Please enter image URL(s), separated by spaces: ").split()

   
    os.makedirs("Fetched_Images", exist_ok=True)

    
    downloaded_hashes = set()

    for url in urls:
        download_image(url, downloaded_hashes)

    print("\nConnection strengthened. Community enriched.")

if _name_ == "_main_":
    main()