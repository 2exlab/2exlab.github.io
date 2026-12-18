# Relatório de execução — Plano de Saneamento Integral

**Data de referência:** 18/12/2026 (America/Recife)  
**Repositório:** `2exlab/2exlab.github.io`  
**Branch principal examinada:** `main`  
**HEAD da main na abertura:** `ce6bd9f5e4ecab50f23619919c10a9160c5d2c36`  
**Mandato:** Issue [#103](https://github.com/2exlab/2exlab.github.io/issues/103)  
**Plano:** `docs/operational/PLANO_SANEAMENTO_INTEGRAL_2026-12-17.md`

## A. Resumo executivo

A continuação retomou o estado real após a integração da PR #105. As PRs #102 e #104 foram reconciliadas com a nova `main` por commits de merge, preservando o histórico original e sem reescrever branches. Ambas continuam em draft e não foram integradas.

- **PR #105:** integrada por squash; merge commit `ce6bd9f5e4ecab50f23619919c10a9160c5d2c36`.
- **PR #102:** branch reconciliada; CI #780 e #782 passaram. A CI #782 validou também a checagem automatizada do RSS 2.0 em `scripts/check_site.py`.
- **PR #104:** branch reconciliada; CI #781 passou em todos os passos do workflow Build site.
- **Main:** build workflow e deploy workflow foram inspecionados. O deploy permanece manual por `workflow_dispatch`; nenhum deploy foi acionado.
- **Research Engine:** configuração v4 tem 55 tópicos, quatro domínios, 30 dias de janela e limite de 15 resultados por tópico. O primeiro ciclo real de coleta não foi executado nesta sessão.
- **Acesso/validação:** não foi possível acessar o site público por HTTP pelas ferramentas disponíveis; clone local falhou por indisponibilidade de resolução DNS; YouTube Studio e Search Console não foram acessados.
- **Gates:** nenhum merge de #102/#104, deploy, preview público, publicação, edição YouTube, mudança administrativa, gasto, trial, crédito ou transação financeira.

## B. Matriz de execução

| Frente | Estado | Evidência / resultado | Pendência |
|---|---|---|---|
| Contexto e governança | Parcialmente concluída | MASTER_PROMPT, AGENTS, PROJECT_CONTEXT, DECISIONS, TASKS, CHANGELOG e plano relidos na main; Issue #103 consultada. PR #105 integrada. | Reconciliar este relatório/documentação por PR draft; não fazer merge. |
| PR #102 — contraste/RSS/deploy docs | CI aprovada | HEAD `07753867b324bf30d526c7cceed3053c42c4477c`; CI #780 e #782 success. Compare main→branch: 5 arquivos alterados, sem commits pendentes da main. | revisão visual real dos três temas; nenhum merge. |
| PR #104 — pesquisa/SEO/UX | CI aprovada; revisão visual pendente | HEAD `c796c20c187bc8f4d2c803c99c7380656d5ba158`; CI #781 success. | Revisão visual de navegação, links e busca; nenhum merge. |
| Workflow científico | Bloqueado parcialmente | Filtros atuais omitem `scripts/research_classification.py`, `tests/test_research_classification.py` e `config/research-topics.json`. Tentativa anterior de gravar arquivo de workflow retornou 403. | Permissão de workflow exigida para aplicar patch; não contornar. |
| Fase 1 — auditoria de repositório/CI | Parcialmente concluída | Workflows build, deploy, discovery, synthesis, smoke e scientific-records lidos. Build CI executa testes offline, Astro/TypeScript, build e checker de páginas/links. | Clone/teste local não executado; package lock ausente; segurança administrativa sem acesso. |
| Fase 2 — UX/acessibilidade | Parcialmente concluída | CSS e semântica das PRs revisados. Contrastes calculados com os tokens de tema. | Inspeção interativa em navegador/dispositivo, zoom 200% e navegação por teclado não executadas. |
| Fase 3 — Research Engine | Parcialmente concluída | Config v4: 55 tópicos; A/B/C/D; 30 dias; 15 resultados/tópico; OpenAlex e Crossref em 55 tópicos; PubMed em 28; Europe PMC em 29; 5 referências normativas. | Primeiro ciclo real de descoberta v4 e smoke test não executados. |
| Fase 4 — SEO/GEO | Parcialmente concluída | Build checker valida HTML, links internos, metadados, canonical, sitemap e robots; schemas revisados no diff #104. | Rotas HTTP em produção, Search Console, processamento do sitemap e OG image não confirmados. |
| Fase 5 — YouTube | Não revalidada nesta sessão | Estado histórico de 17/12 permanece registrado em TASKS/PROJECT_CONTEXT. | Studio, Shorts, descrições, playlists e analytics não foram reabertos; não editar. |
| Fase 6 — governança | Parcialmente concluída | PR #105 integrada; #102/#104 reconciliadas; fila de PRs abertas conferida. | Documentação atualizada nesta PR draft; não integrar sem autorização. |
| Fase 7 — custo/monetização | Parcialmente concluída | Política de custo zero, monetização, privacidade e mensuração relidas. GA4 #31 segue draft. | Nenhuma transação/teste Pix ou verificação de painel financeiro foi realizada. |
| Fase 8 — integração | Parcialmente concluída | CI #780, #781 e #782 success. | Produção, validação visual e novo ciclo de descoberta continuam pendentes. |

## C. Estado técnico e CI

### Branches e PRs do saneamento

| PR | Estado | Branch / HEAD | CI atual | Gate |
|---|---|---|---|---|
| [#102](https://github.com/2exlab/2exlab.github.io/pull/102) | Open, draft, mergeable | `fix/saneamento-contraste-rss-ci-docs` / `07753867b324bf30d526c7cceed3053c42c4477c` | #780 e #782 success | Revisão visual humana; merge separado |
| [#104](https://github.com/2exlab/2exlab.github.io/pull/104) | Open, draft, mergeable | `fix/saneamento-ci-seo-ux-2026-12-17` / `c796c20c187bc8f4d2c803c99c7380656d5ba158` | #781 success | Revisão visual humana; merge separado |
| [#105](https://github.com/2exlab/2exlab.github.io/pull/105) | Merged | Merge commit `ce6bd9f5e4ecab50f23619919c10a9160c5d2c36` | Build anterior aprovado | Concluída |

### Runs confirmados

- [Build #779](https://github.com/2exlab/2exlab.github.io/actions/runs/50213850897) — sucesso no push da main após o merge #105; o workflow de deploy não é acionado por push, pois aceita somente `workflow_dispatch`.\n- [Build #780](https://github.com/2exlab/2exlab.github.io/actions/runs/50214131730) — sucesso: validação de pesquisa, testes offline, setup Node, instalação, Astro/TypeScript, build e checker de páginas/links.
- [Build #781](https://github.com/2exlab/2exlab.github.io/actions/runs/50214148523) — sucesso nos mesmos passos, incluindo compilação Python e JSON.
- [Build #782](https://github.com/2exlab/2exlab.github.io/actions/runs/50214377590) — sucesso; o job executou todos os passos, inclusive o checker atualizado do RSS.

### Workflows observados

- `.github/workflows/build.yml`: `push main`, `pull_request` e `workflow_dispatch`; permissão `contents: read`. Executa `py_compile`, validação JSON, `unittest discover`, `npm install`, `npm run check`, `npm run build` e `scripts/check_site.py`.
- `.github/workflows/deploy.yml`: somente `workflow_dispatch`; build e deploy separados em jobs, mas permissões `pages: write` e `id-token: write` estão no escopo global do workflow, não restritas ao job de deploy. Nenhuma mudança feita.
- `test-scientific-records.yml`: filtros não incluem os três arquivos de classificação/configuração acima. O workflow `build.yml` executa a suíte completa em PRs, mitigando parcialmente a lacuna.
- `discover-research.yml`: agendamento semanal às 09:00 UTC e acionamento manual; escreve inbox e abre PR de revisão, sem publicação de artigo.
- `prepare-synthesis.yml`: acionamento manual, gera dossiês/pacote e abre PR; o próprio workflow declara revisão humana e D-014.
- `smoke-scientific-providers.yml`: manual e em PR do script de smoke; consulta PubMed/Europe PMC com limite de dois registros.

### Reprodutibilidade e segurança

- `package-lock.json` não encontrado na `main`; o build usa `npm install` com dependências declaradas por faixas semver em `package.json`. O CI passou, mas a ausência do lockfile reduz reprodutibilidade. Não fabricar lockfile sem npm/rede em ambiente autorizado.
- Actions referenciadas por tags (por exemplo checkout/setup-node/setup-python); SHA pinning permanece pendente.
- Leitura de branch protection retornou 403. Endpoints de alertas de Dependabot, secret scanning e code scanning não foram acessíveis pela integração. Estado administrativo **não verificado**, não presumido desativado.
- A integração retornou 403 ao tentar gravar arquivo de workflow. Nenhum controle foi contornado.

## D. UX, acessibilidade e integridade de interface

### PR #102

- Skip link e botão de copiar Pix usam foreground `var(--bg)` sobre fundos temáticos, sem alteração de payload, QR ou chave Pix.
- Contraste calculado com tokens atuais:
  - Skip link: 15,97:1 (claro), 19,26:1 (preto), 10,91:1 (sépia).
  - Botão Pix: 7,71:1 (claro), 13,20:1 (preto), 6,93:1 (sépia).
- Valores são cálculos estáticos dos pares de cor declarados; não substituem inspeção de estados hover/focus/disabled ou visual em dispositivo.
- RSS: `<dc:creator>` e namespace Dublin Core substituem `<author>`. Foi adicionada validação XML do feed gerado ao checker.

### PR #104

- Links editoriais com sublinhado persistente, espaçamento vertical em links da navegação/rodapé, heading de cards de tema ajustado de H2 para H3, debounce de 400 ms apenas no anúncio de resultados, filtragem imediata mantida.
- FAQ structured data divergente do texto visível removido; schemas recebem logo e URL do YouTube.
- `og:image` segue pendente de ativo raster e decisão visual.
- Nenhuma revisão visual interativa foi alegada.

## E. Research Engine e integridade científica

- Configuração v4, 55 tópicos e quatro domínios A/B/C/D.
- Janela de 30 dias; limite de 15 resultados por tópico.
- OpenAlex/Crossref declarados em todos os 55 tópicos; PubMed em 28; Europe PMC em 29; os provedores biomédicos permanecem restritos a tópicos que tocam o domínio A.
- Cinco referenciais normativos/técnicos separados da literatura empírica.
- PR #104 endurece `validate_config` e inclui testes de regressão para limites, `secondary_domains` inválido/duplicado e IDs normativos duplicados/malformados.
- CI #781 passou; não houve ciclo real de coleta v4 nem smoke test nesta sessão.
- D-014 permanece: apenas metadados, links e direitos/licenças verificados; sem copiar abstracts ou textos integrais de terceiros.
- A coleta prepara inbox para revisão; não publica conteúdo.

## F. Site, SEO/GEO e produção

- O checker do build valida páginas HTML geradas, títulos, meta description, canonical, idioma, um main, um H1, labels, alt text, links internos, sitemap e robots.
- PR #102 acrescenta validação estrutural do RSS 2.0. A CI #782 passou, incluindo a validação do RSS.
- Tentativas de abrir as rotas públicas principais (home, RSS, sitemap, robots, llms.txt e Sobre) falharam na ferramenta HTTP; clone Git também falhou por DNS indisponível. Não há confirmação HTTP de produção nesta sessão.
- Search Console previsto para 22/12/2026 continua pendente; não houve reenvio de sitemap.
- GA4 permanece não instalado; PR #31 draft por decisão de privacidade.
- Nenhum artigo ou pacote científico foi alterado/publicado.

## G. YouTube, monetização e custo

- Nenhum acesso ao YouTube Studio nesta sessão; nenhum vídeo, Short, playlist, descrição, comentário ou metadado foi editado.
- Estado público histórico de 17/12 permanece como fotografia: vídeos IA e Autismo/TDAH públicos e listados; três playlists públicas; Shorts sem IDs/URLs confirmados; O QUE É? vazia.
- PR #83 permanece draft porque os textos originais dos pacotes de áudio não foram recuperados.
- PR #86 permanece draft e depende de revisão humana do pacote editorial.
- Pix não alterado nem testado financeiramente. PR #102 altera somente contraste do botão e não o payload/chave/QR.
- Nenhum gasto, trial, assinatura, crédito vidIQ ou consumo de serviço pago.

## H. Fila de PRs abertas e recomendação

| PR | Estado verificado | Recomendação / gate |
|---|---|---|
| #31 GA4 | Open, draft | Manter bloqueada por privacidade/consentimento. |
| #52 inbox | Open, draft, base antiga, mergeable false | Não integrar inbox histórico; executar descoberta nova antes de reconciliar. |
| #53 dossiê 2e | Open, draft, base #52, mergeable false, 11.910 adições | Preservar pacote autoral; revisão científica e reconstrução sobre descoberta nova antes de qualquer integração. |
| #75 artigo motivação acadêmica | Open, draft, mergeable false | Revisão científica/humana e rebase; manter `in-review`. |
| #78 HyperFrames | Open, draft, mergeable false, 101 commits | Preservar como histórico; D-028 vigente não usa HyperFrames como fluxo ativo. |
| #79–#81 Dependabot | Open, não draft, mergeable false; cada branch está 27 commits atrás da main | Diff limitado a atualização de Actions: #79 upload-pages-artifact 3→5 (CI histórica #683 success); #80 setup-node 4→7 (CI #684 success); #81 setup-python 5→7 (CI #685 success). Checks são de heads antigos, não da base atual. Solicitar rebase/recriação do Dependabot e CI nova antes de qualquer decisão; não fazer merge sem autorização. |
| #83 biblioteca de pacotes | Open, draft, mergeable false | Não declarar completa sem recuperar os textos originais. |
| #86 pacote Episódio 02 | Open, draft, mergeable true | Revisão humana do pacote; não gerar/upload/publicar automaticamente. |
| #102 | Open, draft, mergeable true | Aguardar CI #782 e revisão visual humana. |
| #104 | Open, draft, mergeable true | Aguardar revisão visual humana. |

## I. Bloqueios e decisões humanas realmente necessárias

1. **Revisão visual de #102/#104:** conferir em navegador/dispositivo os três temas, links/nav e busca, incluindo teclado e zoom. Os cálculos de contraste e a CI não substituem essa validação.
2. **Primeiro ciclo real de descoberta v4:** workflow manual [Discover scientific literature](https://github.com/2exlab/2exlab.github.io/actions/workflows/discover-research.yml), branch `main`, acionamento `Run workflow`. A integração GitHub disponível nesta sessão é somente leitura para workflows e não oferece dispatch; nenhum ciclo real foi iniciado. A execução exige um clique do fundador na interface do GitHub.
3. **Search Console:** conferir o processamento do sitemap em 22/12/2026, sem reenviar repetidamente.
4. **YouTube Studio:** IDs/URLs dos Shorts, descrição/linha Pix, playlists, duração/legendas e verificação avançada continuam sem acesso/confirmação atual.
5. **Permissões GitHub:** correção dos filtros do workflow científico e leitura administrativa de proteção/alertas dependem de permissões não disponíveis à integração.

Não é necessária autorização do fundador para microdecisões técnicas adicionais neste momento. Os gates de merge, deploy e publicação permanecem separados.

## J. Declaração de integridade

**Confirmado:** estado da main e das PRs #102/#104/#105; branches reconciliadas; runs #780/#781 success; estrutura dos workflows e configuração v4; ausência de `package-lock.json`; falha 403 para leitura administrativa e gravação de workflow; CI #782 success.

**Não confirmado:** funcionamento HTTP atual do site; revisão visual real; configuração administrativa de segurança; primeiro ciclo real de coleta; Search Console atual; YouTube Studio e métricas privadas.

**Não executado:** merge de #102/#104, deploy, preview público, publicação/edição YouTube, alteração administrativa, gasto, crédito, trial, transação Pix ou alteração de analytics.

**Limitação de execução local:** clone Git falhou porque o ambiente não conseguiu resolver `github.com`; portanto, não houve execução local. Os testes citados são exclusivamente os resultados de GitHub Actions indicados.

**Conclusão:** o saneamento técnico/documental avançou com branches reconciliadas e CI aprovada, mas o plano integral não pode ser declarado concluído enquanto persistirem os gates humanos, o workflow científico bloqueado, a ausência do primeiro ciclo real de coleta e as verificações externas inacessíveis.
