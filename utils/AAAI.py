# -*- coding: utf-8 -*-
# @Date     : 2024-12-17 15:11:21
# @Author   : WANGKANG
# @Blog     : https://wangkang1717.github.io
# @Email    : 1686617586@qq.com
# @Filepath : utils\AAAI.py
# @Brief    : AAAI下载器
# Copyright 2024 WANGKANG, All Rights Reserved.


from utils.Downloader import *


class AAAI(Downloader):
    def __init__(self):
        pass

    def get_pdf_download_url(self, url):
        xpath_pdf_download_url = '//a[@class="obj_galley_link pdf"]/@href'
        resp = requests.get(url, headers=headers)
        if resp.status_code != 200:
            print("访问失败")
            return None
        # 解析html，获取pdf链接
        html_ = resp.text
        html = etree.HTML(html_)
        pdf_download_url = html.xpath(xpath_pdf_download_url)[0]
        return pdf_download_url
