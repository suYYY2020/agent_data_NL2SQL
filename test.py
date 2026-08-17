from contextlib import contextmanager


@contextmanager
def connect(url:str):
    print(f"建立链接{url}")
    yield f"{url}"
    print(f"关闭链接{url}")

with connect("www.baidu.com") as conn:
    print(f"成功连接{conn}")

