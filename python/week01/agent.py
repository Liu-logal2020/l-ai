class Agent:
    def __init__(self, name, role): # 构造方法
        self.name = name
        self.role = role
        self.memory = []
        self._task_count = 0
        self.task_history = []

    def introduce(self):
        return f"I am {self.name}, my role is {self.role}"

    def remember(self, message):
        self.memory.append(message)
        print(f"已记录记忆：{message}")

    def show_memory(self):
        return self.memory.copy()

    def clear_memory(self):# 3. 清除 memory 时，不影响任务历史。
        self.memory.clear()
        print("记忆已清空！")

    @property   # getter属性访问
    def task_count(self):
        return self._task_count

    def execute_task(self, task):
        print(f"{self.name}正在执行任务：{task}")
        self.remember(f"已完成任务：{task}")
        self.task_history.append(task) # 1. 增加 task_history 属性，保存所有执行过的任务。
        self._task_count += 1   # 4. 每执行一次任务，task_count 增加 1。
        print("任务执行完成！")

    def show_task_history(self):# 2. 增加 show_task_history() 方法，展示任务历史。
        # return self.task_history 这样写外部拿到的是原始列表，可以直接修改Agent内部数据
        return self.task_history.copy()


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
agent.clear_memory()
print(agent.show_memory())
print(agent.task_count)
print(agent.show_task_history())