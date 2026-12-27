import asyncio
import time

import httpx

BASE_URL = "https://jsonplaceholder.typicode.com"


async def get_user(client: httpx.AsyncClient, user_id: int) -> dict | None:
    try:
        response = await client.get(f"{BASE_URL}/users/{user_id}")
        response.raise_for_status()
        return response.json()
    except httpx.TimeoutException:
        print(f"用户{user_id}请求超时")
    except httpx.HTTPStatusError as e:
        print(f"HTTP 状态错误：{e.response.status_code}")
    except httpx.RequestError as e:
        print(f"网络请求失败：{e}")
    return None


async def create_post(client: httpx.AsyncClient, title: str, body: str, user_id: int) -> dict[str, object] | None:
    try:
        url = f"{BASE_URL}/posts"
        payload = {"title": title, "body": body, "userId": user_id}
        response = await client.post(url, json=payload)
        response.raise_for_status()
        return response.json()
    except httpx.TimeoutException:
        print(f"创建文章请求超时")
    except httpx.HTTPStatusError as e:
        print(f"HTTP 状态错误：{e.response.status_code}")
    except httpx.RequestError as e:
        print(f"网络请求失败：{e}")
    return None


async def main() -> None:
    start = time.perf_counter()
    async with httpx.AsyncClient(timeout=5) as client:
        results = await asyncio.gather(
            get_user(client, 1),
            get_user(client, 2),
            get_user(client, 3),
        )
        creat_doc = await create_post(client, "Agent相关文章", "学习Python语言非常重要", 1)
    for user in results:
        if user is None:
            continue
        print(f"用户名:{user['name']}")
        print(f"邮箱:{user['email']}")
        print("-" * 30)
    print("文章创建结果：", creat_doc)
    print(f"总耗时：{time.perf_counter() - start:.2f} 秒")


if __name__ == "__main__":
    asyncio.run(main())
