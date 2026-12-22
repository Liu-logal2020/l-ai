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



