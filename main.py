from download import download
from getLinks import write_links

if __name__ == "__main__":
    err = download()
    if err:
        write_links()
        download()
