from pydantic import BaseModel, Field

from app.core.i18n import gettext as _


class AppErrorSchema(BaseModel):
    error_code: str = Field(
        description=_("Código de erro.")
    )

    detail: str = Field(
        description=_("Descrição do erro.")
    )