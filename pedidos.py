from datetime import date
from pydantic import BaseModel, Field, field_validator


class Pedido(BaseModel):
    cliente_id: int = Field(..., gt=0)
    data_pedido: date
    status: str | None = None
    
    @field_validator('cliente_id')
    @classmethod
    def validar_cliente_id(cls, v):
        if v <= 0:
            raise ValueError('ID do cliente deve ser maior que 0')
        return v