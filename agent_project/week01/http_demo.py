import json

import requests


def get_user(user_id: int) -> dict[str, object]:
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


def create_post(title: str, body: str, user_id: int) -> dict[str, object]:
    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {
        "title": title,
        "body": body,
        "userId": user_id
    }
    response = requests.post(url, json=payload, timeout=10)
    response.raise_for_status()
    return response.json()

def main() -> None:
    try:
        user1 = get_user(1)
        user2 = get_user(2)

        print("用户ID为1的用户名：", user1["name"])
        print("用户ID为1的邮箱：", user1["email"])
        print("用户ID为2的用户名：", user2["name"])
        print("用户ID为2的邮箱：", user2["email"])
        print("------------------")

        agent_info = {
            "name": "liu",
            "role": "学习AI小助手",
            "skill": "python"
        }

        json_dumps = json.dumps(agent_info)
        json_loads = json.loads(json_dumps)
        print(type(json_dumps))
        print(type(json_loads))
        print("------------------")

        result = create_post(
            title="学习Python HTTP",
            body="今天开始学习API调用和JSON处理",
            user_id=1
        )
        print("创建结果：", result)
    except requests.exceptions.Timeout:
        print("请求超时")
    except requests.exceptions.RequestException as e:
        print(f"HTTP 请求失败：{e}")
    except json.JSONDecodeError as e:
        print(f"JSON 解析失败：{e}")

if __name__ == "__main__":
    main()