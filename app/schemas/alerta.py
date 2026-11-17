from datetime import datetime
from pydantic import BaseModel, ConfigDict


class AlertaResponse(BaseModel):
    id: int
    medicao_id: int
    tipo: str
    mensagem: str
    valor: float
    limite: float
    registrado_em: datetime

    model_config = ConfigDict(from_attributes=True)
