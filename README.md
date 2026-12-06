# pairwise-largefile-upload-resume

## 领域

应用开发

## 主题

大文件分片上传续传

## 说明

续传按偏移、失败按分片、合并按序号。

## 目录

- `fullstack/__init__.py`
- `fullstack/upresume.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_upresume.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
