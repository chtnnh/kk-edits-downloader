import sys

import gdown

folder = "downloads\\" if sys.platform == "win32" else "downloads/"


def download() -> int:
    try:
        with open("./links.txt", "r") as f:
            print("Reading links from links.txt")
            links = f.readlines()
            print("Starting downloads")
            for url in links:
                try:
                    filename = gdown.download(url, folder, fuzzy=True)
                    print(f"Downloaded ${filename}")
                except Exception:
                    continue
        return 0
    except FileNotFoundError:
        print("links.txt not found")
        return 1
