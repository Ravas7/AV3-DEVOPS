# Controle de Estoque: Pipeline CI/CD

Trabalho prático de DevOps (UNIJORGE): programa Python de controle de estoque com testes automatizados, integração contínua (CI) via GitHub Actions e publicação contínua (CD) no GitHub Pages.

## Funcionalidades (`estoque.py`)
- **`validar_item(item)`**: valida se o nome não está vazio e se quantidade, mínimo e preço não são negativos.
- **`calcular_valor_total(itens)`**: calcula o valor financeiro total do estoque (`quantidade * preço`).
- **`classificar_situacao(quantidade, minimo)`**: classifica cada produto como `OK`, `REPOR` ou `ESGOTADO`.
- **`listar_reposicao(itens)`**: retorna a lista de nomes dos itens que precisam de reposição.

## Estrutura do Projeto
- `estoque.py`: regras de negócio do controle de estoque.
- `tests/test_estoque.py`: suíte com 9 testes automatizados utilizando `unittest`.
- `gerar_site.py`: script que gera a página estática (`site/index.html`) exibindo os dados do estoque e o hash do commit publicado.
- `.github/workflows/ci-cd.yml`: pipeline automatizado que executa os testes a cada `push` na `main` e publica no GitHub Pages apenas se os testes passarem.
- `REGISTRO.md`: diário técnico com os hashes, links das execuções e logs de todas as etapas.

## Página Publicada
Acesse o painel gerado pelo pipeline em: https://ravas7.github.io/AV3-DEVOPS/

## Equipe
1. Pedro Ravi Lisboa Monteiro (`Ravas7`)
2. Lucas Jesus de Brito Moura (`LucasMoureta`)
3. Eduardo Pitas de Souza
4. Igor de Jesus Bezerra
5. Breno Cristhian Ferreira Martins
6. Cauan Marques Santos de Santana
7. Paulo Vitor Oliveira Lopes
