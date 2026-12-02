import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from estoque import (
    calcular_valor_total,
    classificar_situacao,
    listar_reposicao,
    validar_item,
)


def criar_item(nome="Caneta", quantidade=10, minimo=5, preco=2.5):
    return {"nome": nome, "quantidade": quantidade, "minimo": minimo, "preco": preco}


class TestEstoque(unittest.TestCase):
    def test_valor_total_de_varios_itens(self):
        itens = [criar_item(), criar_item("Caderno", 4, 2, 15.0)]
        self.assertEqual(calcular_valor_total(itens), 85.0)

    def test_valor_total_lista_vazia(self):
        self.assertEqual(calcular_valor_total([]), 0)

    def test_situacao_ok_acima_do_minimo(self):
        self.assertEqual(classificar_situacao(10, 5), "OK")

    def test_situacao_repor_quando_igual_ao_minimo(self):
        self.assertEqual(classificar_situacao(5, 5), "REPOR")

    def test_situacao_esgotado_com_quantidade_zero(self):
        self.assertEqual(classificar_situacao(0, 5), "ESGOTADO")

    def test_listar_reposicao_ignora_itens_ok(self):
        itens = [
            criar_item("Caneta", 10, 5),
            criar_item("Borracha", 2, 5),
            criar_item("Lápis", 0, 5),
        ]
        self.assertEqual(listar_reposicao(itens), ["Borracha", "Lápis"])

    def test_validar_item_valido(self):
        item = criar_item()
        self.assertEqual(validar_item(item), item)

    def test_validar_item_quantidade_negativa(self):
        with self.assertRaises(ValueError):
            validar_item(criar_item(quantidade=-1))

    def test_validar_item_nome_vazio(self):
        with self.assertRaises(ValueError):
            validar_item(criar_item(nome="  "))


if __name__ == "__main__":
    unittest.main()
