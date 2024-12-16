# -*- coding: utf-8 -*-
# @Date     : 2024-12-14 20:09:06
# @Author   : WANGKANG
# @Blog     : https://wangkang1717.github.io
# @Email    : 1686617586@qq.com
# @Filepath : main.py
# @Brief    : 爬取dblp论文
# Copyright 2024 WANGKANG, All Rights Reserved.
from utils.common import *
import utils.ACL as ACL

headers = {
    "Accept": "text/html, */*; q=0.01",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6,de-DE;q=0.5,de;q=0.4",
    "Cache-Control": "no-cache",
    "Connection": "keep-alive",
    "Pragma": "no-cache",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0",
    "X-Requested-With": "XMLHttpRequest",
}


def search_dblp(keyword, h="30", b="0", s="ydvspc", debug=False):
    """
    搜索dblp论文
    """
    url = "https://dblp.uni-trier.de/search/publ/inc"
    params = {"q": keyword, "h": h, "b": b, "s": s}
    response = requests.get(url, headers=headers, params=params)

    if response.status_code == 200:
        if debug:
            with open("test.html", "w", encoding="utf-8") as f:
                f.write(response.text)
        return True, response.text
    else:
        return False, None


def parse_search_html(html_):
    """
    下载论文
    """
    xpath_items = '//li[@class="entry inproceedings toc"]'
    xpath_title = './cite/span[@class="title"]'
    xpath_url = "./nav/ul/li[1]/div[1]/a/@href"
    xpath_journal_name = "./@id"

    html = etree.HTML(html_)
    items = html.xpath(xpath_items)

    res = []
    for item in items:
        title = item.xpath(xpath_title)[0].text
        url = item.xpath(xpath_url)[0]
        journal_name = item.xpath(xpath_journal_name)[0].split("/")[1]
        # print(title, url, journal_name)
        res.append({"title": title, "url": url, "journal_name": journal_name})
    return res


def download_paper(keyword, h="30", s="ydvspc", debug=False):
    idx = -1
    while True:
        idx += 1
        flag, html = search_dblp(keyword=keyword, h=h, b=str(idx), s=s, debug=debug)
        if flag:
            res = parse_search_html(html)
        else:
            print("请求失败")
            exit(0)
        if len(res) == 0:
            break
        print(f"================ current_page: {idx} ================")
        for item in res:
            if item["journal_name"] in ["acl", "emnlp", "naacl"]:
                ACL.download(item)
            elif item["journal_name"] == "sigir":
                pass
            elif item["journal_name"] == "icml":
                pass
            elif item["journal_name"] == "aaai":
                pass
    print("下载完成")


if __name__ == "__main__":
    download_paper("Retrieval-Augmented Generation streamid:conf/naacl: ", debug=True)
