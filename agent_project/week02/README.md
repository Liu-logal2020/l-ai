
## Day 08：Pydantic数据校验与结构化输出
Pydantic作用：定义数据结构、校验数据、转换类型，并生成结构化数据

让AI返回的数据能够被python程序可靠地使用

- AgentTask(**data)：我已经有一个字典，现在把它拆开传给模型。
- AgentTask.model_validate(data)：我拿到一份数据，请 Pydantic 按模型规则校验并创建对象。


AgentTask
任务本身：ID、名称、当前状态、结果、重试次数

execution_history
每次执行的历史记录
Attempt 1：failed
Attempt 2：failed
Attempt 3：success

这套思想以后会延伸到LangGraph的状态管理、Agent执行追踪和企业级任务审计