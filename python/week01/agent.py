import time
from functools import wraps


def log_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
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


class Agent:
    def __init__(self, name, role) -> None:  # 构造方法
        self.name = name
        self.role = role
        self.memory: list[str] = []
        self._task_count = 0
        self.task_history: list[str] = []
        self.skills: list[str] = []
        self.agent_info: dict[str, object] = {}

    def add_skill(self, skill: str) -> None:
        self.skills.append(skill)

    def add_skills(self, *args: str) -> None:
        self.skills.extend(args)

    def show_skills(self) -> list[str]:
        return self.skills.copy()  # 这个是浅拷贝

    def introduce(self) -> str:
        return f"I am {self.name}, my role is {self.role}"

    def remember(self, message: str) -> None:
        self.memory.append(message)
        print(f"已记录记忆：{message}")

    def show_memory(self):
        return self.memory.copy()

    def clear_memory(self) -> None:  # 3. 清除 memory 时，不影响任务历史。
        self.memory.clear()
        print("记忆已清空！")

    @property  # getter属性访问
    def task_count(self):
        return self._task_count

    @log_decorator
    def execute_task(self, task: str) -> None:
        time.sleep(1)
        # print(f"{self.name}正在执行任务：{task}")
        self.remember(f"已完成任务：{task}")
        self.task_history.append(task)  # 1. 增加 task_history 属性，保存所有执行过的任务。
        self._task_count += 1  # 4. 每执行一次任务，task_count 增加 1。
        # print("任务执行完成！")

    def show_task_history(self) -> list[str]:  # 2. 增加 show_task_history() 方法，展示任务历史。
        # return self.task_history 这样写外部拿到的是原始列表，可以直接修改Agent内部数据
        return self.task_history.copy()

    def set_config(self, **kwargs: object) -> None:
        self.agent_info.update(kwargs)


agent = Agent("ResearchAgent", "研究助手")

# agent.add_skill("Python")
# agent.add_skill("LangGraph")
# agent.add_skill("RAG")
#
agent.execute_task("学习 AI Agent")

# agent.add_skills("Python", "Java", "RAG")
#
# agent.add_skills(
#     "LangGraph",
#     "MCP",
#     "Spring AI"
# )
#
# print(agent.show_skills())

# print(agent.show_skills())
# print(agent.show_memory())
# print(agent.show_task_history())
# print(agent.task_count)
# print(agent.agent_info)

# agent = Agent("research agent", "research assistant")
# print(agent.introduce())
# agent.remember("learn ai agent")
# agent.remember("study python")
# print(agent.show_memory())
# agent.clear_memory()
# print(agent.show_memory())
#
# agent.execute_task("学习 python")
# agent.execute_task("学习 langchain")
# agent.execute_task("开发AI Agent")
# print(agent.show_memory())
# print(agent.task_count)
# agent.clear_memory()
# print(agent.show_memory())
# print(agent.task_count)
# print(agent.show_task_history())
