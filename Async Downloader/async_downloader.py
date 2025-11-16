
import aiohttp
import asyncio
import os
import ssl
from pathlib import Path
from urllib.parse import urlparse

semaphore = asyncio.Semaphore(5)  # Limit concurrent downloads

# Create downloads folder if it doesn't exist
DOWNLOADS_DIR = Path("downloads").resolve()  # Get absolute path
DOWNLOADS_DIR.mkdir(exist_ok=True)
print(f"✓ Downloads folder created/verified at: {DOWNLOADS_DIR}")

async def download_with_retry(session, url, filename, retries=3):
    filepath = DOWNLOADS_DIR / filename
    print(f"📥 Downloading: {url}")
    print(f"   → Saving to: {filepath}")
    
    for attempt in range(retries):
        try:
            async with session.get(url, ssl=False) as resp:
                data = await resp.read()
                with open(filepath, "wb") as f:
                    f.write(data)
                file_size = filepath.stat().st_size
                print(f"✅ Downloaded: {filename} ({file_size:,} bytes)")
                print(f"   📍 Full path: {filepath.absolute()}")
                return
        except Exception as e:
            print(f"⚠️  Retry {attempt+1}/{retries} for {url}")
            print(f"   Error: {e}")
            await asyncio.sleep(1)
    print(f"❌ Failed to download after {retries} retries: {url}")


async def worker(queue, session):
    while True:
        url, filename = await queue.get()
        async with semaphore:
            await download_with_retry(session, url, filename)
        queue.task_done()


async def main(urls):
    queue = asyncio.Queue()
    async with aiohttp.ClientSession() as session:
        # Add tasks to queue

        for i, url in enumerate(urls):
            # Extract filename from URL
            path = urlparse(url).path
            filename = Path(path).name or f"file_{i}"
            queue.put_nowait((url, filename))

        # Create workers
        workers = [asyncio.create_task(worker(queue, session)) for _ in range(10)]

        # Wait for all tasks to finish
        await queue.join()

        # Cancel workers
        for w in workers:
            w.cancel()
    
    # Verify downloads
    print("\n" + "="*60)
    print("📊 DOWNLOAD SUMMARY")
    print("="*60)
    if DOWNLOADS_DIR.exists():
        files = list(DOWNLOADS_DIR.glob("*"))
        print(f"✓ Downloads directory exists at: {DOWNLOADS_DIR}")
        print(f"✓ Total files downloaded: {len(files)}")
        for f in files:
            size = f.stat().st_size
            print(f"   • {f.name} ({size:,} bytes)")
    else:
        print(f"✗ ERROR: Downloads directory not found at {DOWNLOADS_DIR}")
    print("="*60 + "\n")


if __name__ == "__main__":
    # Example URLs — real downloadable files
    urls = [
        "https://www.w3.org/WAI/WCAG21/Techniques/pdf/G194.pdf",
        "https://www.w3.org/TR/WCAG20/wcag20.pdf",
        "https://raw.githubusercontent.com/python/cpython/main/README.rst"
    ]
    asyncio.run(main(urls))