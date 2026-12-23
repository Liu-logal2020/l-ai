import time
from functools import wraps
from typing import Any, Callable


def log_decorator(func: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start_time = time.perf_counter()
        print(f"任务开始：{func.__name__}")
        try:
            result = func(*args, **kwargs)
            print(f"任务完成：{func.__name__}")
            return result
        except Exception as e:
            print(f"任务失败：{func.__name__}，原因：{e}")
            raise
        finally:
            end_time = time.perf_counter()
            print(f"任务{func.__name__}执行耗时：{end_time - start_time:.4f}秒")

    return wrapper
