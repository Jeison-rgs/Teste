from pydantic import BaseModel, Field, field_validator


class ItemCompra(BaseModel):
    pedido_id: int = Field(..., gt=0)
    produto_id: int = Field(..., gt=0)
    quantidade: int = Field(..., gt=0)
    preco_unitario: float = Field(..., ge=0)
    
    @field_validator('pedido_id')
    @classmethod
    def validar_pedido_id(cls, v):
        if v <= 0:
            raise ValueError('ID do pedido deve ser maior que 0')
        return v
    
    @field_validator('produto_id')
    @classmethod
    def validar_produto_id(cls, v):
        if v <= 0:
            raise ValueError('ID do produto deve ser maior que 0')
        return v
    
    @field_validator('quantidade')
    @classmethod
    def validar_quantidade(cls, v):
        if v <= 0:
            raise ValueError('Quantidade deve ser maior que 0')
        return v
    
    @field_validator('preco_unitario')
    @classmethod
    def validar_preco_unitario(cls, v):
        if v < 0:
            raise ValueError('Preço unitário não pode ser negativo')
        return v