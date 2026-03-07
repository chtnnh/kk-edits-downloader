import copy
import re

import requests


def get_page_contents(url: str, visited: list) -> str:
    if url in visited:
        print(f"Already visited {url}")
        return ""
    visited += url
    response = requests.get(url)
    if response.status_code != 200:
        print(f"Failed to retrieve {url}, status: {response.status_code}")
        return ""
    return response.text


def parse_page_contents(html_content: str) -> tuple:
    local_pattern = r'href="\./.{,12}"'
    drive_pattern = r'https://drive.google.com/file/d/.{33,36}/view.{2,19}"'

    return (
        re.findall(local_pattern, html_content),
        re.findall(drive_pattern, html_content),
    )


def write_links():
    url = "https://www.karankanchanedits.com"
    visited = []
    local_links = set()
    drive_links = set()

    html_content = get_page_contents(url, visited)
    temp = parse_page_contents(html_content)
    local_links = local_links | set(temp[0])
    drive_links = drive_links | set(temp[1])
    local_links_copy = copy.copy(local_links)

    while True:
        n = len(local_links)
        for link in local_links_copy:
            full_link = (
                url + link[7:-1]
            )  # ignore the href=". and the closing " in the string match
            html_content = get_page_contents(full_link, visited)
            temp = parse_page_contents(html_content)
            local_links = local_links | set(temp[0])
            drive_links = drive_links | set(temp[1])
        if len(local_links) != n:
            local_links_copy = local_links - local_links_copy
            n = len(local_links)
        else:
            break

    print(local_links)
    print(drive_links)

    with open("./links.txt", "w+") as f:
        final_links = list(map(lambda x: x[:-1] + "\n", drive_links))
        f.writelines(final_links)
        print("Written links to links.txt")
