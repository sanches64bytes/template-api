from pydantic import BaseModel, Field


class AppErrorSchema(BaseModel):
    error_code: str = Field(
        description="Código de erro."
    )

    detail: str = Field(
        description="Descrição do erro."
    )