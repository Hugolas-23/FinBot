from datetime import date
from decimal import Decimal
from enum import Enum
from typing import Literal
from pydantic import BaseModel, Field

class Categoria(str, Enum):
    ALIMENTACAO = "Alimentação"
    SAUDE = "Saúde"
    MORADIA = "Moradia"
    TRANSPORTE = "Transporte"
    EDUCACAO = "Educação"
    LAZER = "Lazer"
    INVESTIMENTO = "Investimento"
    OUTRAS = "Outras"

class TransacaoExtraida(BaseModel):
    tipo: Literal["despesa", "receita"]
    valor: Decimal = Field(gt=0)
    descricao: str
    categoria: Categoria
    data: date | None = None
    
#dados = transacao.model_dump(mode="json")