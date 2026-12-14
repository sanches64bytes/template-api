from pydantic import BaseModel


class AppErrorSchema(BaseModel):
    code: str
    message: str