# -*- coding: utf-8 -*-
# @Date     : 2024-12-17 15:03:17
# @Author   : WANGKANG
# @Blog     : https://wangkang1717.github.io
# @Email    : 1686617586@qq.com
# @Filepath : utils\ICML.py
# @Brief    : ICML下载器
# Copyright 2024 WANGKANG, All Rights Reserved.

from utils.Downloader import *


class ICML(Downloader):
    def __init__(self):
        pass

    def get_pdf_download_url(self, url):
        xpath_pdf_download_url = '//a[@class="citation_pdf_url"]/@href'
        resp = requests.get(url, headers=headers)
        if resp.status_code != 200:
            print("访问失败")
            return None
        # 解析html，获取pdf链接
        html_ = resp.text
        html = etree.HTML(html_)
        pdf_download_url = "https://openreview.net" + html.xpath(xpath_pdf_download_url)[0]
        return pdf_download_url
