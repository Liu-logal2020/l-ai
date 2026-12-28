from pydantic import ValidationError

from agent_project.week01.agent import Agent
from agent_project.week02.models import AgentTask, TaskExecutionRecord
from datetime import datetime, timezone


def main() -> None:
    agent = Agent("WeatherAgent", "天气助手")

    task1 = AgentTask(
        task_id=1,
        task_name="查询东京天气",
        status="pending"
    )

    # 1. 添加任务
    agent.add_task(task1)

    # 2. 查询任务
    task = agent.get_task_by_id(1)
    print(task)

    # 3. 更新任务
    # success = agent.update_task_status(
    #     task_id=1,
    #     status="success",
    #     result="东京今天多云"
    # )
    # print("更新成功：", success)

    # 4. 查看历史
    print(agent.show_task_history())

    # 5. 尝试重复添加
    # agent.add_task(task1)

    # pending -> running
    agent.update_task_status(1, "running")

    # running -> success
    agent.update_task_status(
        1,
        "success",
        "东京今天多云"
    )

    # success -> running，应该抛出异常
    agent.update_task_status(1, "running")


def main1() -> None:
    task1 = AgentTask(
        task_id=1,
        task_name="查询天气",
        status="running"
    )

    task2 = AgentTask(
        task_id=2,
        task_name="查询新闻",
        status="pending"
    )

    # 测试一：列表是否独立
    print(task1.execution_history is task2.execution_history)

    # 测试二：添加执行记录
    record = TaskExecutionRecord(
        attempt=1,
        status="running",
        started_at=datetime.now(timezone.utc)
    )

    task1.execution_history.append(record)

    print(task1.model_dump_json(indent=4))  # 日期会被序列化成 ISO 8601 字符串

    # 测试三：非法状态是否被拦截
    try:
        task1.execution_history[0].status = "finished"
    except ValidationError as e:
        print("执行记录更新失败：")
        print(e)


if __name__ == "__main__":
    main1()
