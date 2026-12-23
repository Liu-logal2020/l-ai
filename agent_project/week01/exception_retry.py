import time
from functools import wraps


def retry(max_retries=3, delay=2):
    if max_retries < 0:
        raise ValueError("max_retries 不能小于 0")

    if delay < 0:
        raise ValueError("delay 不能小于 0")

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries + 1):
                try:
                    print(f"任务第{attempt + 1}次执行")
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries:
                        print(f"任务最终失败：{e}")
                        raise  # 它能保留原始异常的traceback
                    print(f"任务执行失败：{e}")
                    print(f"准备第{attempt + 1}次重试")
                    time.sleep(delay)

        return wrapper

    return decorator


count = 0


class AgentTest:

    @retry(max_retries=1, delay=2)
    def execute_task(self, task: str) -> str:
        global count
        count += 1

        if count < 3:
            raise Exception("任务执行失败")

        return f"任务完成：{task}"


agent = AgentTest()
print(agent.execute_task("研究 LangGraph"))
