class Agent:
    def __init__(self, name, role):
        self.name = name
        self.role = role
        self.memory = []
        self._task_count = 0

    def introduce(self):
        return f"I am {self.name}, my role is {self.role}"

    def remember(self, message):
        self.memory.append(message)
        print(f"已记录记忆：{message}")

    def show_memory(self):
        return self.memory

    def clear_memory(self):
        self.memory.clear()
        print("记忆已清空！")

    @property
    def task_count(self):
        return self._task_count

    def execute_task(self, task):
        print(f"{self.name}正在执行任务：{task}")
        self.remember(f"已完成任务：{task}")
        self._task_count += 1
        print("任务执行完成！")

    @task_count.setter
    def task_count(self, value):
        self._task_count = value


agent = Agent("research agent", "research assistant")
print(agent.introduce())
agent.remember("learn ai agent")
agent.remember("study python")
print(agent.show_memory())
agent.clear_memory()
print(agent.show_memory())

agent.execute_task("学习 python")
agent.execute_task("学习 langchain")
agent.execute_task("开发AI Agent")
print(agent.show_memory())
print(agent.task_count)
