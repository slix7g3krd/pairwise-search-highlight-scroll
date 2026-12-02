# pairwise-search-highlight-scroll

## 领域

应用开发

## 主题

搜索结果高亮与定位

## 说明

结果按分片追加、高亮按文本偏移合并、响应按查询序号丢弃。

## 目录

- `web/__init__.py`
- `web/srchighlight.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_srchighlight.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
