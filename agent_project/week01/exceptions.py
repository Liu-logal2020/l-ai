class AgentException(Exception):
    pass

class TaskExecutionException(AgentException):
    """任务执行异常"""
    pass

class AgentConfigException(AgentException):
    """Agent 配置异常"""
    pass
