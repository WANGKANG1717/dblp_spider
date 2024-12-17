# DblpSpider

DblpSpider是一个用于从[DBLP](https://dblp.uni-trier.de/)网站自动搜索和下载论文的爬虫工具。它支持根据关键词搜索相关论文，并根据不同的期刊或会议下载相应的资源。

## 特性

- 根据关键词搜索DBLP论文
- 自动下载ACL、SIGIR、ICML、AAAI和IEEE等期刊的论文

## 安装

确保你已安装Python环境，并安装所需的Python库。你可以使用`pip`安装所需的依赖库。

```bash
pip install requests lxml
```

## 用法

1. 克隆该项目到本地：

   ```bash
   git clone git@gitee.com:purify_wang/dblp_spider.git
   cd dblp_spider
   ```

2. 打开`main.py`文件，你可以根据需要修改搜索关键词和其他参数。

    ```python
    DblpSpider().download_paper("Retrieval-Augmented Generation", debug=True)
    DblpSpider().download_paper("Retrieval-Augmented Generation streamid:conf/acl:", debug=True)
    ```

3. 运行爬虫：

   ```bash
   python main.py
   ```

## 示例

以下是一个简单的使用示例：

```python
spider = DblpSpider()
spider.download_paper("Retrieval-Augmented Generation", debug=True)
```

## License

该项目采用 [GPL-3.0](LICENSE) 许可证。

## 联系我

- 作者：WANGKANG
- 邮箱：1686617586@qq.com
- 博客：[WANGKANG的博客](https://wangkang1717.github.io)
```
