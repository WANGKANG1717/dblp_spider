import requests
from lxml import etree
import os

save_dir = "./papers"

headers = {
    "Accept": "text/html, */*; q=0.01",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6,de-DE;q=0.5,de;q=0.4",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Pragma": "no-cache",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0",
    "X-Requested-With": "XMLHttpRequest",
}


def download_file(url):
    """
    下载文件
    """
    if not url:
        return False

    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    file_path = os.path.join(save_dir, url.split("/")[-1])

    if os.path.exists(file_path):
        print("文件已存在")
        return True

    resp = requests.get(url, headers=headers)
    if resp.status_code != 200:
        return False
    with open(file_path, "wb") as f:
        f.write(resp.content)
    return True
