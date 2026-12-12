
from typing import Any
from pydantic import BaseModel, Field, field_validator


class Config(BaseModel):
    WIDTH: int = Field(..., ge=2, le=50)
    HEIGHT: int = Field(..., ge=2, le=50)
    ENTRY: str = Field(..., min_length=3, max_length=5)
    EXIT: str = Field(..., min_length=3, max_length=5)
    OUTPUT_FILE: str = Field(..., min_length=1)
    PERFECT: bool = False
    SEED: int | None = 42

    @field_validator("ENTRY", "EXIT")
    @classmethod
    def validar_coordenadas(cls, value: str) -> str:
        try:
            x, y = value.split(",")
            int(x)
            int(y)
        except (ValueError, AttributeError):
            raise ValueError("Coordenadas inválidas. Use o formato x,y")
        return value


def lendo_o_config(caminho: str) -> Config:
    dados: dict[str, Any] = {}

    with open(caminho, "r", encoding="utf-8") as file:
        for numero, linha in enumerate(file, start=1):
            linha = linha.strip()

            if not linha or linha.startswith("#"):
                continue

            if "=" not in linha:
                raise ValueError(
                    f"Erro na linha {numero}: formato inválido"
                )

            chave, valor = linha.split("=", 1)

            chave = chave.strip()
            valor = valor.strip()

            if not chave or not valor:
                raise ValueError(
                    f"Erro na linha {numero}: chave ou valor vazio"
                )

            if chave in dados:
                raise ValueError(
                    f"Configuração duplicada: {chave}"
                )

            dados[chave] = valor

    # Converter os valores para os tipos esperados
    for chave in ("WIDTH", "HEIGHT"):
        if chave in dados:
            dados[chave] = int(dados[chave])

    if "PERFECT" in dados:
        valor = str(dados["PERFECT"]).lower()

        if valor not in ("true", "false"):
            raise ValueError("PERFECT deve ser True ou False")

        dados["PERFECT"] = valor == "true"

    if "SEED" in dados:
        valor = str(dados["SEED"]).lower()
        dados["SEED"] = None if valor == "none" else int(valor)

    return Config(**dados)
