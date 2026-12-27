import asyncio
import time


def execute_tool(name: str, delay: int, result: str) -> dict[str, object]:
    print(f"{name} start")
    time.sleep(delay)
    print(f"{name} end")
    return {
        "tool": name,
        "result": result
    }


async def execute_tool_async(name: str, delay: int, result: str) -> dict[str, object]:
    try:
        print(f"{name} start")
        await asyncio.sleep(delay)
        print(f"{name} end")
        return {
            "tool": name,
            "result": result
        }
    finally:
        print(f"{name} 执行清理逻辑")


async def run_async():  # 内部使用了await，所以必须定义为异步函数
    try:
        start = time.perf_counter()
        results = await asyncio.gather(
            execute_tool_async("get_weather", 2, "返回天气信息"),
            execute_tool_async("get_news", 3, "返回新闻信息"),
            execute_tool_async("get_stock", 4, "返回股票信息"),
            return_exceptions=True  # 不是让异常消失，而是将异常对象作为结果列表中的元素返回
        )
        print("异步结果：", results)
        print(f"异步总耗时：{time.perf_counter() - start:.2f}秒")
    except asyncio.CancelledError:
        print("gather 被取消")


def run_sync():
    start = time.perf_counter()
    results = [
        execute_tool("get_weather", 2, "返回天气信息"),
        execute_tool("get_news", 3, "返回新闻信息"),
        execute_tool("get_stock", 4, "返回股票信息")
    ]
    print("同步结果：", results)
    print(f"同步总耗时：{time.perf_counter() - start:.2f}秒")


async def get_slow_api():
    await asyncio.sleep(10)

async def get_slow_api_result():
    try:
        await asyncio.wait_for(get_slow_api(), timeout=3)
    except asyncio.TimeoutError as e:
        print("API请求超时")
        raise



"""同步和异步不是写在一起执行，而是通过不同的执行入口进行对比"""


def main():  # 负责组织程序执行流程，它本身不需要异步等待
    run_sync()
    print("=" * 40)
    asyncio.run(run_async())
    print("=" * 40)
    asyncio.run(get_slow_api_result())

if __name__ == "__main__":
    main()
