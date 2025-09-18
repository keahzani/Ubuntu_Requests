import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """Extract filename from URL or generate one if missing."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:  # No filename in URL
        filename = "downloaded_image.jpg"
    return filename

def file_exists(filepath, content):
    """Check if a file with the same content already exists to prevent duplicates."""
    if os.path.exists(filepath):
        with open(filepath, "rb") as f:
            existing_content = f.read()
            if hashlib.sha256(existing_content).hexdigest() == hashlib.sha256(content).hexdigest():
                return True
    return False

def fetch_image(url):
    """Download an image from a URL and save it into Fetched_Images directory."""
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch the image with respect for the server
        headers = {"User-Agent": "UbuntuImageFetcher/1.0"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Handle bad responses gracefully

        # Check Content-Type to confirm it’s an image
        if "image" not in response.headers.get("Content-Type", ""):
            print(f"✗ The URL does not point to an image: {url}")
            return

        # Get filename
        filename = get_filename_from_url(url)
        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicate downloads
        if file_exists(filepath, response.content):
            print(f"⚠️ Duplicate skipped: {filename}")
            return

        # Save the image
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Get multiple URLs from user
    urls = input("Please enter one or more image URLs (separated by spaces): ").split()

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched. 🌍")

if __name__ == "__main__":
    main()
