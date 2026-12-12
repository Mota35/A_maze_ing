class ConfigError(Exception):
    def __init__(self, message: str = "Erro ao validar as entradas") -> None:
        super().__init__(message)


class PositionError(ConfigError):
    """Posição inválida no labirinto."""
    def __init__(self, message: str | None = None) -> None:
        if message is None:
            super().__init__(
                f"{"="*54}\n"
                f"  A entrada e a saida nao pode estar na mesma celula.\n"
                f"  Edite o file config.txt.\n"
                f"{"="*54}\n"
            )
        else:
            if message == "E":
                super().__init__(
                    f"{"="*53}\n"
                    f"      Ops! A estrada esta fora do labirinto.\n"
                    f"      Edite o file config.txt.\n"
                    f"{"="*53}"
                )
            elif message == "S":
                super().__init__(
                    f"{"="*53}\n"
                    f"      Ops! A saida esta fora do labirinto.\n"
                    f"      Edite o file config.txt.\n"
                    f"{"="*53}\n"
                )
            elif message == "E_42":
                super().__init__(
                    f"{"="*53}\n"
                    f"      Ops! A estrada esta dentro da celula 42.\n"
                    f"      Edite o file config.txt.\n"
                    f"{"="*53}\n"
                )
            else:
                super().__init__(
                    f"{"="*53}\n"
                    f"      Ops! A saida esta dentro da celula 42.\n"
                    f"      Edite o file config.txt.\n"
                    f"{"="*53}\n"
                )
