# -*- coding: utf-8 -*-
# @Date     : 2024-12-17 14:57:48
# @Author   : WANGKANG
# @Blog     : https://wangkang1717.github.io
# @Email    : 1686617586@qq.com
# @Filepath : utils\SIGIR.py
# @Brief    : SIGIR下载器
# Copyright 2024 WANGKANG, All Rights Reserved.


from utils.Downloader import *


class SIGIR(Downloader):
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
        xpath_pdf_download_url = '//a[@class="btn btn--pdf red"]/@href'
        html_ = resp.text
        html = etree.HTML(html_)
        res_download_url = html.xpath(xpath_pdf_download_url)[0]
        if res_download_url:
            pdf_download_url = res_download_url
        else:
            pdf_download_url = None
        return pdf_download_url

    def get_pdf_name(self, title, url):
        return self.convert_to_chinese_punctuation(title) + ".pdf"
