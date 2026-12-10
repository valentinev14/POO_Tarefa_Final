"""Funções auxiliares de validação usadas pelas entidades."""


def inteiro(valor, msg):
    try:
        if isinstance(valor, bool):
            raise ValueError
        if isinstance(valor, float) and not valor.is_integer():
            raise ValueError
        return int(valor)
    except (TypeError, ValueError):
        raise ValueError(msg)


def decimal(valor, msg):
    try:
        v = float(valor)
    except (TypeError, ValueError):
        raise ValueError(msg)
    if v != v or v in (float("inf"), float("-inf")):
        raise ValueError(msg)
    return v
