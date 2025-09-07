import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_images():
    # Prompt user for multiple URLs (comma-separated)
    urls = input("Enter image URLs (separated by commas): ").strip().split(",")

    # Create directory if it doesn't exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    for url in urls:
        url = url.strip()
        if not url:
            continue  # skip empty entries

        try:
            # Fetch the image
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            # Extract filename from URL
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)

            # If no filename, generate one
            if not filename or '.' not in filename:
                filename = f"image_{uuid.uuid4().hex}.jpg"

            save_path = os.path.join(save_dir, filename)

            # Save image in binary mode
            with open(save_path, "wb") as f:
                f.write(response.content)

            print(f"✅ Saved: {save_path}")

        except requests.exceptions.MissingSchema:
            print(f" Invalid URL: {url} (must start with http:// or https://)")
        except requests.exceptions.HTTPError as e:
            print(f" HTTP Error for {url}: {e}")
        except requests.exceptions.ConnectionError:
            print(f" Connection error for {url}")
        except requests.exceptions.Timeout:
            print(f" Timeout when fetching {url}")
        except Exception as e:
            print(f" Unexpected error for {url}: {e}")

if __name__ == "__main__":
    fetch_images()
