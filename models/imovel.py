from dataclasses import dataclass

@dataclass
class Imovel:
    tipo: str
    base: float


@dataclass
class Apartamento(Imovel):
    def __init__(self):
        super().__init__(tipo="apartamento", base=700.0)


@dataclass
class Casa(Imovel):
    def __init__(self):
        super().__init__(tipo="casa", base=900.0)


@dataclass
class Estudio(Imovel):
    def __init__(self):
        super().__init__(tipo="estudio", base=1200.0)