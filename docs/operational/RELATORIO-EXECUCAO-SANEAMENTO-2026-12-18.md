# Relatório de execução — saneamento 2ex-lab

**Data:** 18/12/2026  
**Repositório:** https://github.com/2exlab/2exlab.github.io  
**Branch principal:** `main`  
**HEAD antes deste registro (PR #108):** `c4b9cfdf90404dd875e4dbc86d6d0cd9e343591b`  
**HEAD após a PR #108:** `8a3a224de569050c4d0354ff2b0a1d0a37fbbdfe` (merge por `2exlab`, 18/12/2026 03:40 UTC). PR #105 integrada (`ce6bd9f`); PR #106 segue open/draft sobre base antiga, supersedida como candidata a merge.

## Resultado desta etapa

A validação visual do fundador para o escopo das PRs #102 e #104 foi aprovada. As duas frentes técnicas foram integradas à `main`, com preservação do histórico e sem deploy de produção.

| Item | Resultado | Evidência |
|---|---|---|
| PR #102 — contraste, RSS e documentação de deploy | Integrada por squash | Commit `5525d02648fad5844c6ef76c50500e915b949327`; build pós-merge [#50218464188](https://github.com/2exlab/2exlab.github.io/actions/runs/50218464188) success |
| PR #104 — lote B original | Fechada como substituída | Conflito após #102 em `src/layouts/BaseLayout.astro`; nenhum trabalho descartado |
| PR #107 — reaplicação do lote B sobre a nova main | Integrada por squash | Commit `c4b9cfdf90404dd875e4dbc86d6d0cd9e343591b`; CI build [#50218629038](https://github.com/2exlab/2exlab.github.io/actions/runs/50218629038) e metadata-contract [#50218629032](https://github.com/2exlab/2exlab.github.io/actions/runs/50218629032), ambos success; build pós-merge [#50218723988](https://github.com/2exlab/2exlab.github.io/actions/runs/50218723988) success |
| Validação visual humana | Aprovada pelo fundador | Confirmação recebida em 18/12/2026 |

## Alterações integradas

- Correção de contraste no tema preto para skip link e botão de cópia Pix, sem alterar o payload Pix.
- RSS corrigido para usar `dc:creator` em vez de `author`; checker XML/estrutura adicionado.
- Documentação de deploy alinhada ao repositório/site corretos e ao fluxo manual com autorização específica.
- Proveniência OpenAlex/Crossref preservada e mesclada sem duplicação, incluindo provedor, consulta, URL da requisição e `retrieved_at`.
- Testes de regressão para adaptadores e validação da configuração científica.
- Ajustes de links editoriais, navegação, headings, debounce do anúncio da busca e dados estruturados.
- Template de PR para documentar objetivo, escopo, testes, riscos e gates.

## Pendências e limites

1. A fila antiga da PR #52 contém 654 registros do primeiro ciclo; 479 foram identificados sem proveniência antes da correção. Não usar essa fotografia para síntese editorial. Regenerar a fila após a correção estar na `main` e auditar os metadados resultantes.
2. A atualização dos filtros `paths` em `.github/workflows/test-scientific-records.yml` permaneceu bloqueada por resposta 403 da integração. Não houve tentativa de contornar permissões.
3. Acesso às configurações administrativas, branch protection, secrets e segurança não foi ampliado nesta etapa.
4. Search Console e YouTube Studio não foram atualizados nem modificados nesta etapa.
5. Nenhum deploy, preview público, publicação/agendamento de conteúdo, alteração de GA4/Pix/YouTube, gasto ou serviço pago foi executado.

## Separação entre validações

- **CI da PR #102:** build aprovado em #50214377590.
- **Build pós-merge #102:** #50218464188 success.
- **CI da PR #107:** build #50218629038 e metadata-contract #50218629032 success.
- **Build pós-merge #107:** #50218723988 success.
- **Deploy de produção:** não executado; continua manual e sujeito a autorização específica.
- **Site público após as novas integrações:** não declarado como verificado ao vivo nesta etapa.

## Próximas ações seguras

- Regenerar e auditar a fila científica usando a proveniência corrigida, sem transformar registros descobertos automaticamente em conteúdo aprovado.
- Preparar patch e instrução mínima para o filtro de paths do workflow científico; aguardar permissão legítima para gravar o arquivo de workflow.
- Continuar a auditoria de segurança, acessibilidade, Search Console e YouTube apenas com dados e permissões efetivamente disponíveis.
- Manter deploy e publicação separados da integração de código.
