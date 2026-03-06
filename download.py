import gdown


def download() -> int:
    try:
        with open("./links.txt", "r") as f:
            links = f.readlines()
            for url in links:
                gdown.download(url, "downloads/", fuzzy=True)
        return 0
    except FileNotFoundError:
        return 1
