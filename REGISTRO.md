# Registro do trabalho — Pipeline CI/CD

> Preencha cada etapa logo depois de executá-la. Use os **7 primeiros caracteres** do SHA de cada commit
> e cole os **links completos** das execuções da aba Actions. Trechos de log vão dentro de blocos de código.

## Identificação

- **Repositório:** https://github.com/Ravas7/AV3-DEVOPS
- **Página publicada:** https://
- **Integrantes (nome completo — usuário do GitHub):**
  1.
  2.
  3.
  4.
  5.
  6.
  7.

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

```
cole aqui as linhas "Ran ... tests" e "OK"
```

- **Explique com suas palavras o papel de `on`, `jobs` e `steps` no seu workflow:** `on` define quando o
  workflow roda (a cada push na `main`). `jobs` reúne os trabalhos executados, cada um em sua máquina
  virtual; nesta etapa só existe o job `testes`. `steps` são os passos do job, em ordem: baixar o código,
  preparar o Python e executar os testes. Se um passo falha, o job falha.

## Etapa 5 — Falha controlada e correção

- **Commit com o erro proposital:** `458d943` — **o que foi alterado:** em `calcular_valor_total`, a
  multiplicação `quantidade * preco` virou a soma `quantidade + preco`.
- **Link da execução com falha:** https://github.com/Ravas7/AV3-DEVOPS/actions/runs/46979582294
- **Trecho do log com o teste reprovado:**

```
cole aqui o FAIL e a linha AssertionError
```

- **Valor obtido:** 31.5 **Valor esperado:** 85.0
- **Por que o teste falhou:** com a soma, o cálculo virou (10 + 2,50) + (4 + 15,00) = 31,50, em vez de
  (10 x 2,50) + (4 x 15,00) = 85,00. O `test_valor_total_de_varios_itens` detectou a diferença.
- **Commit de correção:** `d2f0a17`
- **Link da execução após a correção:** https://github.com/Ravas7/AV3-DEVOPS/actions/runs/46979680492

## Etapa 6 — Publicação no GitHub Pages

- **Commit que adicionou a publicação:** `_______`
- **Link da execução:**
- **Endereço da página:**
- **Commit exibido na página:** `_______` — é o mesmo da execução? Por quê?
- **Explique o caminho do commit até a página (onde os testes rodam, onde o Python roda, o que o Pages entrega):**

## Etapa 7 — Bloqueio da publicação

- **Commit com teste falhando:** `_______`
- **Link da execução:**
- **Estado do job de testes:** ________ **Estado do job de publicação:** ________
- **Commit exibido na página antes da correção:** `_______`
- **Qual linha do workflow impediu a publicação e por quê isso é importante:**
- **Commit de correção:** `_______` — **link da execução:**
- **Commit exibido na página depois da correção:** `_______`

## Etapa 8 — Documentação final

- **Commit final do README e deste registro:** `_______`

## Dificuldades encontradas (opcional)

- Problema:
- Como resolvemos:
