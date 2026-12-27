# Python 工程基础训练
```angular2html
从Python基础走向AI工程开发
```


**本周最终目标**

独立开发一个Python API数据助手，为后续接入大模型API做准备。

## day01 Python OOP
面向对象编程

**学习目标：理解如何用Python创建一个Agent类。**

为什么要先学OOP？

因为后面开发AI Agent时，需要管理模型、工具、记忆、任务状态。面向对象编程能够帮助你组织这些代码。

### 今天的任务：Day 01 验收
你已经完成了 Agent 类的基础实现，包括：
- remember()：保存记忆。
- show_memory()：展示记忆。
- clear_memory()：清除记忆。
- task_count：统计任务数量。
- execute_task()：执行并记录任务。
接下来做一个小升级。

### Day 01 进阶挑战：给 Agent 增加任务历史记录。

要求：
1. 增加 task_history 属性，保存所有执行过的任务。
2. 增加 show_task_history() 方法，展示任务历史。
3. 清除 memory 时，不影响任务历史。
4. 每执行一次任务，task_count 增加 1。

## Day 02：Python 类型系统与数据结构
重点看「数据类型、容器、类型注解」

Python      Java        示例
str         string      "hello"
int         int/Integer  100
float       double      3.14
bool        boolean     True
list        ArrayList   [1,2,3]
tuple       不完全对应   (1,2,3)
dict        HashMap     {"name":"tom"}
set         HashSet     {1,2,3}

### 请完成下面 5 项：
1. 给 Agent 所有方法增加参数和返回值类型注解。
2. 给 memory 和 task_history 增加类型注解。
3. 增加 skills 属性，类型为 list[str]。
4. 增加 agent_info 属性，类型为 dict[str, str]。
5. 增加 add_skill() 方法和 show_skills() 方法。

## Day 03：Python 函数进阶

@overload
def sorted(
    iterable: Iterable[SupportsRichComparisonT], /, *, key: None = None, reverse: bool = False
) -> list[SupportsRichComparisonT]: ...
- `/`：`iterable` 只能位置传参；
- `*`：`key`、`reverse` 必须关键字传参；
- `SupportsRichComparisonT`：元素必须支持比较；
- `@overload`：只用于类型检查，不改变运行时逻辑。

### 任务一：改造 Agent，支持批量添加技能
### 任务二：增加 Agent 配置参数
要求：
- 使用 **kwargs 接收参数。
- 保存到 self.agent_info。
- 支持更新已有配置。

### 任务三：实现日志装饰器
给 execute_task() 增加装饰器，要求：
1. 执行前打印任务开始。
2. 执行后打印任务完成。
3. 打印执行耗时。
4. 保留原方法的返回值。
5. 支持传入任务参数。

如果原函数抛出异常，后面的任务完成和耗时统计都不会执行。
生产环境中，我们通常希望无论任务成功还是失败，都记录执行耗时。
重点理解：
- try：执行原始业务逻辑。
- except：记录异常。
- raise：继续抛出原异常，不吞掉错误。
- finally：无论成功还是失败都会执行。
这在 Agent 调用外部 API、数据库和模型时非常重要。

一个额外的工程细节：装饰器也可以统计失败次数
你现在的装饰器已经具备日志和耗时统计能力。下一步可以让它记录任务执行成功还是失败。
这类设计在 AI Agent 中很常见，因为模型调用、工具调用都可能失败。
另外，你的 execute_task() 当前没有显式返回值，因此返回 None 是正常的；装饰器保留返回值的能力已经实现。

### 任务四：挑战题
实现一个 retry 装饰器，让 Agent 任务失败时自动重试。
要求：
- 任务失败时自动重试。
- 最多重试 3 次（不包含第一次执行）。
- 成功后立即返回结果，不再重试。
- 全部失败后，抛出最后一次异常。
- 打印每次重试的次数。
提示：这里会用到带参数的装饰器，它比你刚才写的普通装饰器多一层函数。

带参数的装饰器有3层：
第一层收配置，第二层收函数，第三层执行函数。
```
@retry(max_retries=3, delay=2)
def execute_task():
    ...

decorator = retry(max_retries=3, delay=2)
execute_task = decorator(execute_task)

整个过程分成两步：
1. retry() 接收配置，返回 decorator。
2. decorator() 接收原函数，返回 wrapper。
```

## Day 04：Python 异常处理、模块与包管理

1. Python 异常处理：try、except、else、finally
2. 自定义异常：设计 Agent 专属异常
3. 模块与包：import、from、init.py
4. 虚拟环境：venv、pip
5. 实战：将 Agent 拆分为多个 Python 文件


项目结构
ai_agent/
    __init__.py
    agent.py
    tools.py
    exceptions.py
main.py
requirements.txt

### import
避免循环导入
```python
# 导入整个模块
import time

# 导入模块中的指定内容
from time import sleep

# 导入并起别名
import time as t

# 导入多个指定内容
from time import sleep, perf_counter
```

### 模块
-m ：按照模块名称运行，而不是直接按照文件路径运行
python -m agent_project.main

```bash
python agent_project/main.py
__name__: __main__
__package__: None
__file__: ~/l-ai/agent_project/main.py

python -m agent_project.main.py 
__name__: agent_project.main
__package__: agent_project
__file__: ~/agent_project/main.py
/opt/miniconda3/envs/l-ai/bin/python: Error while finding module specification for 'agent_project.main.py' (ModuleNotFoundError: __path__ attribute not found on 'agent_project.main' while trying to find 'agent_project.main.py'). Try using 'agent_project.main' instead of 'agent_project.main.py' as the module name.


from agent_project.week01.agent import Agent 
请从当前能找到的顶层目录中，找到agent_project文件夹，再进入到week01，最后找到agent.py，把里面的agent导入进来

python -m agent_project.main
我要运行的是一个叫agent_project.main的模块，请从当前项目目录开始寻找
```

## Day 05：API调用和JSON处理

## Day 06：asyncio 异步编程
异步不代表同时占用多个CPU核心，而是当一个任务遇到I/O等待时，事件循环可以调度其他任务继续执行。
这特别适合AI Agent，因为Agent经常需要等待：
- LLM API响应
- 数据库查询
- 向量数据库检索
- 外部工具调用

### 三个核心
- async 声明异步函数
- await 等待一个可等待对象完成
- asyncio Python内置异步编程库

### 协程
看起来像是多线程执行，但协程特点在于是一个线程执行
那和多线程比协程有什么优势呢？
- 极高的执行效率：因为子程序切换不是线程切换，而是由程序自身控制，因此没有线程切换开销，和多线程比，线程数量越多，协程的性能优势就越明显
- 不需要多线程的锁机制：因为只有一个线程，不存在同时写变量冲突，在协程中控制共享资源不加锁，只需要判断状态就好了，所以执行效率比多线程高很多
Python对协程的支持是通过generator实现的


## Day 07：异步 HTTP 请求（Async HTTP）
- 理解 requests 和 httpx 的区别。
- [ ] 学会使用 httpx.AsyncClient。
- [ ] 掌握异步 GET 和 POST。
- [ ] 使用 asyncio.gather() 并发请求多个 API。
- [ ] 掌握超时与异常处理。
- [ ] 实现一个并发 API 工具调用器。








