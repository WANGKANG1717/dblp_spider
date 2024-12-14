# -*- coding: utf-8 -*-
# @Date     : 2024-12-14 20:09:17
# @Author   : WANGKANG
# @Blog     : https://wangkang1717.github.io
# @Email    : 1686617586@qq.com
# @Filepath : ACL.py
# @Brief    : 通过dblp爬取ACL论文到本地
# Copyright 2024 WANGKANG, All Rights Reserved.

from utils.common import *


def download(item):
    # print(item)
    print("正在下载：", item["title"])
    pdf_download_url = get_pdf_download_url(item["url"])

    print("下载链接：", pdf_download_url)
    flag = download_file(pdf_download_url)
    if flag:
        print("下载成功")
    else:
        print("下载失败")
    print("=" * 50)


def get_pdf_download_url(url):
    """
    访问url，获取pdf链接
    """
    xpath_pdf_download_url = '//div[@class="acl-paper-link-block"]/a[@class="btn btn-primary"]/@href'
    resp = requests.get(url, headers=headers)
    if resp.status_code != 200:
        print("访问失败")
        return None
    # 解析html，获取pdf链接
    html_ = resp.text
    html = etree.HTML(html_)
    pdf_download_url = html.xpath(xpath_pdf_download_url)[0]
    return pdf_download_url
