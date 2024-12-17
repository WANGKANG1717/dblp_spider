# -*- coding: utf-8 -*-
# @Date     : 2024-12-14 20:09:06
# @Author   : WANGKANG
# @Blog     : https://wangkang1717.github.io
# @Email    : 1686617586@qq.com
# @Filepath : main.py
# @Brief    : 爬取dblp论文
# Copyright 2024 WANGKANG, All Rights Reserved.
from utils.Downloader import *
from utils.ACL import ACL
from utils.IEEE import IEEE
from utils.SIGIR import SIGIR
from utils.ICML import ICML
from utils.AAAI import AAAI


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
    xpath_items = '//li[@class="entry inproceedings toc"]|//li[@class="entry article toc"]'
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
                ACL().download(item)
            elif item["journal_name"] == "sigir":
                SIGIR().download(item)
            elif item["journal_name"] == "icml":
                ICML().download(item)
            elif item["journal_name"] == "aaai":
                AAAI().download(item)
            elif item["journal_name"] == "access":
                IEEE().download(item)
    print("下载完成")


# Retrieval-Augmented Generation streamid:conf/acl:
# Retrieval-Augmented Generation streamid:conf/sigir:
# Retrieval-Augmented Generation streamid:conf/icml:
# Retrieval-Augmented Generation streamid:conf/aaai: 
# Deep Learning streamid:journals/access:
if __name__ == "__main__":
    download_paper("Retrieval-Augmented Generation streamid:conf/aaai: ", debug=True)
