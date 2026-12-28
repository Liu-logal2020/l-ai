from week02.models import ALLOWED_TRANSITIONS
from .decorators import log_decorator
from .exceptions import TaskExecutionException, AgentConfigException
from ..week02.models import AgentTask, TaskStatus


class Agent:
    def __init__(self, name: str, role: str) -> None:  # 构造方法
        if not name or not name.strip():
            raise AgentConfigException("任务名称不可为空")
        if not role or not role.strip():
            raise AgentConfigException("任务角色不可为空")

        self.name = name
        self.role = role
        self.memory: list[str] = []
        self._task_count = 0
        self.task_history: list[AgentTask] = []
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

    def show_memory(self) -> list[str]:
        return self.memory.copy()

    def clear_memory(self) -> None:  # 3. 清除 memory 时，不影响任务历史。
        self.memory.clear()
        print("记忆已清空！")

    @property  # getter属性访问
    def task_count(self):
        return self._task_count

    @log_decorator
    def execute_task(self, task: str) -> str:
        # 1. 参数校验
        if not task or not task.strip():
            raise TaskExecutionException("任务不能为空")

        # 2. 执行业务
        print(f"开始执行任务：{task}")
        result = f"任务完成：{task}"

        # 3. 更新状态
        self.remember(f"已完成任务：{task}")
        # self.task_history.append(task)
        self._task_count += 1
        return result

    def add_task(self, task: AgentTask) -> None:
        if self.get_task_by_id(task.task_id) is not None:
            raise TaskExecutionException(f"任务ID：{task.task_id}已存在")

        self.task_history.append(task)

    def show_task_history(self) -> list[dict[str, object]]:  # 2. 增加 show_task_history() 方法，展示任务历史。
        # return self.task_history 这样写外部拿到的是原始列表，可以直接修改Agent内部数据
        return [task.model_dump() for task in self.task_history]

    def set_config(self, **kwargs: object) -> None:
        self.agent_info.update(kwargs)

    def get_task_by_id(self, task_id: int) -> AgentTask | None:
        for task in self.task_history:
            if task.task_id == task_id:
                return task
        return None

    def update_task_status(self, task_id: int, status: TaskStatus, result: str = "") -> bool:
        task = self.get_task_by_id(task_id)

        if task is None:
            return False

        allowed = ALLOWED_TRANSITIONS[task.status]

        if status not in allowed:
            raise TaskExecutionException(
                f"不允许从 {task.status} 转换到 {status}"
            )

        task.status = status
        task.result = result
        return True

# agent = Agent("ResearchAgent", "研究助手")

# agent.add_skill("Python")
# agent.add_skill("LangGraph")
# agent.add_skill("RAG")
#
# agent.execute_task("学习 AI Agent")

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
