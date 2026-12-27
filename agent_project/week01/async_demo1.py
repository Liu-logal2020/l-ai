import asyncio
import time


async def say_hello():  # 返回一个coroutine协程对象 定义一个可以异步执行的函数
    print("Hello Agent")


async def task_a():
    print("task a run")
    await asyncio.sleep(2)  # 表示当前协程等待，同时把执行机会交还给事件循环
    print("task a end")


async def task(name: str, delay: int):
    print(f"{name} start")
    await asyncio.sleep(delay)
    print(f"{name} end")
    return f"{name}的结果"


async def main():
    # await say_hello() # 在异步函数中等待另一个异步操作
    # await task_a()
    start = time.perf_counter()
    results = await asyncio.gather( # 可以调度多个可等待对象并发执行，并在它们完成后返回结果
        task("任务A", 4),
        task("任务B", 3),
        task("任务C", 1)
    )
    print("结果：", results)
    print(f"总耗时：{time.perf_counter() - start:.2f}秒")


asyncio.run(main())  # 启动事件循环，执行main()
