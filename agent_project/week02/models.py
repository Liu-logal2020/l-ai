from datetime import datetime
from typing import Literal, Any, Self

from pydantic import BaseModel, Field, field_validator, ConfigDict


class WeatherInfo(BaseModel):
    city: str = Field(min_length=1)
    temperature: float = Field(ge=-100, le=100)
    weather: str
    suggestion: str = Field(min_length=1)


weather = WeatherInfo(
    city="Tokyo",
    temperature=12.5,
    weather="Cloudy",
    suggestion="remember to bring a coat"
)

# print(weather)
# print(weather.city)
# print(weather.model_dump())
# print(weather.model_dump_json())


TaskStatus = Literal["pending", "running", "success", "failed"]
ExecutionStatus = Literal["running", "success", "failed"]

ALLOWED_TRANSITIONS: dict[TaskStatus, set[TaskStatus]] = {
    "pending": {"running"},
    "running": {"success", "failed"},
    "success": set(),
    "failed": set(),
}


class TaskExecutionRecord(BaseModel):
    model_config = ConfigDict(validate_assignment=True)

    attempt: int = Field(gt=0)
    status: ExecutionStatus
    error_message: str = ""
    started_at: datetime
    finished_at: datetime | None = None


class AgentTask(BaseModel):
    model_config = ConfigDict(validate_assignment=True)

    task_id: int = Field(gt=0)
    task_name: str = Field(min_length=1)
    status: TaskStatus
    result: str = ""
    retry_count: int = Field(default=0, ge=0)
    execution_history: list[TaskExecutionRecord] = Field(
        default_factory=list)  # default_factory=list：为每个任务创建独立的列表，避免多个对象共享同一个可变默认值

    @field_validator("task_name")
    @classmethod
    def validate_task_name(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("任务名称不能全为空格")
        return value

# task = AgentTask(
#     task_id=1,
#     task_name="查询天气",
#     status="success",
#     result="东京今天多云"
# )


# data = {
#     "task_id": "101",
#     "task_name": "查询新闻",
#     "status": "success",
#     "result": "今日科技新闻"
# }

# task = AgentTask.model_validate(data)
#
# print(task.task_id)
# print(task.model_dump())
# print(task.model_dump_json())
