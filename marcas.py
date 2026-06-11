from pydantic import BaseModel, Field, field_validator


class Marca(BaseModel):
    nome: str = Field(..., min_length=3)
    pais_origem: str | None = None
    
    @field_validator('nome')
    @classmethod
    def validar_nome(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('Nome não pode ser vazio')
        return v.strip()