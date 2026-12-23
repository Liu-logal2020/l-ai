from agent_project.week01.agent import Agent
from agent_project.week01.exceptions import AgentException, AgentConfigException


def main() -> None:
    try:
        agent = Agent(
            name="AI Agent",
            role="智能助手",
        )
        agent.add_skills("Python", "Java", "RAG")

        agent.set_config(
            model="GPT",
            temperature=0.7,
            max_tokens=2000
        )

        agent.remember("用户正在学习 Python 工程化")
        result = agent.execute_task("学习 Python 模块和包")

        print(result)
        print("技能：", agent.show_skills())
        print("记忆：", agent.show_memory())
        print("任务历史：", agent.show_task_history())
        print("任务数量：", agent.task_count)

    except AgentConfigException as e:
        print(f"Agent 配置异常：{e}")
    except AgentException as e:
        print(f"Agent 业务异常：{e}")


if __name__ == "__main__":
    main()

# print("__name__:", __name__)
# print("__package__:", __package__)
# print("__file__:", __file__)
