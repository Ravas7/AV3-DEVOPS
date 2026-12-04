# Registro do trabalho — Pipeline CI/CD

> Preencha cada etapa logo depois de executá-la. Use os **7 primeiros caracteres** do SHA de cada commit
> e cole os **links completos** das execuções da aba Actions. Trechos de log vão dentro de blocos de código.

## Identificação

- **Repositório:** https://github.com/Ravas7/AV3-DEVOPS
- **Página publicada:** https://ravas7.github.io/AV3-DEVOPS/
- **Integrantes (nome completo — usuário do GitHub):**
  1. Pedro Ravi Lisboa Monteiro — Ravas7
  2. Lucas Jesus de Brito Moura — LucasMoureta
  3. Eduardo Pitas de Souza —
  4. Igor de Jesus Bezerra —
  5. Breno Cristhian Ferreira Martins —
  6. Cauan Marques Santos de Santana —
  7. Paulo Vitor Oliveira Lopes —

---

## Etapa 1 — Repositório criado

- **Commit:** `acef4dd`
- **O que foi feito:** repositório público com a branch `main`, o `README.md` inicial e o `.gitignore`.

## Etapa 2 — Código Python

- **Commit(s):** `f500987`
- **Arquivo(s) criado(s):** `estoque.py`
- **O que o programa faz (em 3 a 5 linhas):** controla um estoque simples. Cada item tem nome, quantidade,
  quantidade mínima e preço. O programa valida os dados, calcula o valor total do estoque,
  classifica a situação de cada item (OK, REPOR ou ESGOTADO) e lista o que precisa de reposição.
- **Funções principais e o que cada uma recebe e devolve:**

| Função | Recebe | Devolve |
| --- | --- | --- |
| `validar_item` | um item (dicionário) | o próprio item, ou lança `ValueError` se for inválido |
| `calcular_valor_total` | lista de itens | soma de quantidade x preço, com 2 casas decimais |
| `classificar_situacao` | quantidade e mínimo | `"OK"`, `"REPOR"` ou `"ESGOTADO"` |
| `listar_reposicao` | lista de itens | lista com os nomes dos itens a repor |

## Etapa 3 — Testes automatizados

- **Commit:** `3b8cc98`
- **Arquivo:** `tests/test_estoque.py`
- **Testes criados:**

| Teste | O que verifica | Valor esperado |
| --- | --- | --- |
| `test_valor_total_de_varios_itens` | 10 x 2,50 + 4 x 15,00 | `85.0` |
| `test_valor_total_lista_vazia` | caso especial: lista vazia | `0` |
| `test_situacao_ok_acima_do_minimo` | quantidade 10, mínimo 5 | `"OK"` |
| `test_situacao_repor_quando_igual_ao_minimo` | caso especial: quantidade igual ao mínimo | `"REPOR"` |
| `test_situacao_esgotado_com_quantidade_zero` | caso especial: quantidade zero | `"ESGOTADO"` |
| `test_listar_reposicao_ignora_itens_ok` | só entram itens esgotados ou a repor | `["Borracha", "Lápis"]` |
| `test_validar_item_valido` | item com dados corretos | o próprio item |
| `test_validar_item_quantidade_negativa` | caso especial: quantidade -1 | `ValueError` |
| `test_validar_item_nome_vazio` | caso especial: nome só com espaços | `ValueError` |

## Etapa 4 — Workflow de integração contínua (CI)

- **Commit:** `258b125`
- **Link da execução:** https://github.com/Ravas7/AV3-DEVOPS/actions/runs/46979458735
- **Evento que disparou a execução:** `push` na branch `main`
- **Trecho do log com o resultado dos testes:**
