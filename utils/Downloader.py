# -*- coding: utf-8 -*-
# @Date     : 2024-12-17 13:37:36
# @Author   : WANGKANG
# @Blog     : https://wangkang1717.github.io
# @Email    : 1686617586@qq.com
# @Filepath : utils\Downloader.py
# @Brief    : 下载器
# Copyright 2024 WANGKANG, All Rights Reserved.

import requests
from lxml import etree
import os
import re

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


class Downloader:

    def __init__(self):
        pass

    def convert_to_chinese_punctuation(self, text):
        punctuation_map = {
            ".": "。",
            "\\": "-",
            "/": "-",
            ":": "：",
            "*": "_",
            "?": "？",
            '"': "'",
            "<": "《",
            ">": "》",
            "|": "-",
        }

        for eng_punct, chi_punct in punctuation_map.items():
            text = text.replace(eng_punct, chi_punct)

        return text

    def download_file(self, url, name=None):
        """
        下载文件
        """
        if not url:
            return False

        if not os.path.exists(save_dir):
            os.makedirs(save_dir)

        if not name:
            raise

        file_path = os.path.join(save_dir, name)

        if os.path.exists(file_path):
            print("文件已存在")
            return True

        resp = requests.get(url, headers=headers)
        if resp.status_code != 200:
            return False
        with open(file_path, "wb") as f:
            f.write(resp.content)
        return True

    def download(self, item):
        """
        获取下载链接，并下载文件
        """
        # print(item)
        print("正在下载：", item["title"])
        pdf_download_url = self.get_pdf_download_url(item["url"])
        pdf_file_name = self.get_pdf_name(item["title"], pdf_download_url)
        print("下载链接：", pdf_download_url)
        # print("文件名：", pdf_file_name)
        flag = self.download_file(pdf_download_url, pdf_file_name)
        if flag:
            print("下载成功")
        else:
            print("下载失败")
        print("=" * 50)

    def get_pdf_download_url(self, url):
        """
        获取pdf下载链接
        """
        ...

    def get_pdf_name(self, title, url):
        """
        获取pdf文件名
        """
        return self.convert_to_chinese_punctuation(title) + ".pdf"
