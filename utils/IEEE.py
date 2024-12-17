# -*- coding: utf-8 -*-
# @Date     : 2024-12-17 13:23:21
# @Author   : WANGKANG
# @Blog     : https://wangkang1717.github.io
# @Email    : 1686617586@qq.com
# @Filepath : utils\IEEE.py
# @Brief    : IEEE下载器
# Copyright 2024 WANGKANG, All Rights Reserved.


from utils.Downloader import *


class IEEE(Downloader):
    def __init__(self):
        pass

    def get_pdf_download_url(self, url) -> dict:
        resp = requests.get(url, headers=headers, allow_redirects=True)
        if resp.status_code != 200:
            print("访问失败")
            return None
        with open("ieee.html", "w", encoding="utf-8") as f:
            f.write(resp.text)
        # 解析html，获取pdf链接
        html_ = resp.text
        res_download_url = re.search(r'"pdfUrl":"(.*?)"', html_, re.M)
        if res_download_url:
            pdf_download_url = "https://ieeexplore.ieee.org" + res_download_url.group(1)
        else:
            pdf_download_url = None
        return pdf_download_url

    def get_pdf_name(self, title, url):
        return self.convert_to_chinese_punctuation(title) + ".pdf"
