from pydantic import BaseModel, Field, field_validator

#Model
class Produto(BaseModel):
    nome: str = Field(..., min_length=3)
    preco: float = Field(..., ge=0)
    estoque: int = Field(..., ge=0)
    marca_id: int | None = None
    
    @field_validator('nome')
    @classmethod
    def validar_nome(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('Nome não pode ser vazio')
        return v.strip()
    
    @field_validator('preco')
    @classmethod
    def validar_preco(cls, v):
        if v < 0:
            raise ValueError('Preço não pode ser negativo')
        return v
    
    @field_validator('estoque')
    @classmethod
    def validar_estoque(cls, v):
        if v < 0:
            raise ValueError('Estoque não pode ser negativo')
        return v