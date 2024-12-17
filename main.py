# -*- coding: utf-8 -*-
# @Date     : 2024-12-14 20:09:06
# @Author   : WANGKANG
# @Blog     : https://wangkang1717.github.io
# @Email    : 1686617586@qq.com
# @Filepath : main.py
# @Brief    : 爬取dblp论文
# Copyright 2024 WANGKANG, All Rights Reserved.

from utils.DblpSpider import DblpSpider


# Retrieval-Augmented Generation streamid:conf/acl:
# Retrieval-Augmented Generation streamid:conf/sigir:
# Retrieval-Augmented Generation streamid:conf/icml:
# Retrieval-Augmented Generation streamid:conf/aaai:
# Deep Learning streamid:journals/access:
if __name__ == "__main__":
    DblpSpider().download_paper("Retrieval-Augmented Generation", debug=True)
