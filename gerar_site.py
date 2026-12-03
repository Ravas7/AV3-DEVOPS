import os
from estoque import calcular_valor_total, classificar_situacao, listar_reposicao

itens_exemplo = [
    {"nome": "Caderno", "quantidade": 10, "minimo": 5, "preco": 15.00},
    {"nome": "Caneta", "quantidade": 3, "minimo": 5, "preco": 2.50},
    {"nome": "Borracha", "quantidade": 0, "minimo": 4, "preco": 1.50},
]

commit_sha = os.getenv("GITHUB_SHA", "local")[:7]
valor_total = calcular_valor_total(itens_exemplo)
reposicao = listar_reposicao(itens_exemplo)

linhas_tabela = ""
for item in itens_exemplo:
    situacao = classificar_situacao(item["quantidade"], item["minimo"])
    linhas_tabela += f"""
        <tr>
            <td>{item['nome']}</td>
            <td>{item['quantidade']}</td>
            <td>{item['minimo']}</td>
            <td>R$ {item['preco']:.2f}</td>
            <td><strong>{situacao}</strong></td>
        </tr>
    """

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Controle de Estoque — AV3 DevOps</title>
    <style>
        body {{ font-family: Arial, sans-serif; max-width: 800px; margin: 40px auto; padding: 0 20px; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
        th, td {{ border: 1px solid #ccc; padding: 10px; text-align: left; }}
        th {{ background-color: #f4f4f4; }}
        .badge {{ background: #222; color: #fff; padding: 4px 8px; border-radius: 4px; font-family: monospace; }}
    </style>
</head>
<body>
    <h1>Controle de Estoque — Pipeline CI/CD</h1>
    <p><strong>Commit publicado:</strong> <span class="badge">{commit_sha}</span></p>
    <p><strong>Valor total do estoque:</strong> R$ {valor_total:.2f}</p>
    <p><strong>Itens para reposição:</strong> {', '.join(reposicao) if reposicao else 'Nenhum'}</p>
    <table>
        <thead>
            <tr>
                <th>Item</th>
                <th>Quantidade</th>
                <th>Mínimo</th>
                <th>Preço</th>
                <th>Situação</th>
            </tr>
        </thead>
        <tbody>
            {linhas_tabela}
        </tbody>
    </table>
</body>
</html>
"""

os.makedirs("site", exist_ok=True)
with open("site/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Site gerado com sucesso para o commit {commit_sha}")
