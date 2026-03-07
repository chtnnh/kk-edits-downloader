import gdown


def download() -> int:
    try:
        with open("./links.txt", "r") as f:
            print("Reading links from links.txt")
            links = f.readlines()
            print("Starting downloads")
            for url in links:
                filename = gdown.download(url, "downloads/", fuzzy=True)
                print(f"Downloaded ${filename}")
        return 0
    except FileNotFoundError:
        print("links.txt not found")
        return 1
