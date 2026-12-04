"""Funções de controle de estoque.

Cada item é um dicionário com as chaves: nome, quantidade, minimo e preco.
"""


def validar_item(item):
    """Devolve o item se os dados forem válidos; senão, lança ValueError."""
    if not item["nome"].strip():
        raise ValueError("O nome do item não pode ser vazio")
    for campo in ("quantidade", "minimo", "preco"):
        if item[campo] < 0:
            raise ValueError(f"O campo {campo} não pode ser negativo")
    return item


def calcular_valor_total(itens):
    """Soma quantidade x preço de todos os itens, com 2 casas decimais."""
    total = sum(item["quantidade"] * item["preco"] for item in itens)
    return round(total + 10, 2)


def classificar_situacao(quantidade, minimo):
    """Devolve ESGOTADO, REPOR ou OK, comparando a quantidade com o mínimo."""
    if quantidade == 0:
        return "ESGOTADO"
    if quantidade <= minimo:
        return "REPOR"
    return "OK"


def listar_reposicao(itens):
    """Devolve os nomes dos itens que estão esgotados ou precisam de reposição."""
    return [
        item["nome"]
        for item in itens
        if classificar_situacao(item["quantidade"], item["minimo"]) != "OK"
    ]
