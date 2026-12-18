# TASKS — Quadro operacional do 2ex-lab

**Regra:** status deve refletir evidência atual. Não marcar como concluído apenas porque foi discutido ou planejado.

## Próximas ações

### P1 — Nome do recebedor Pix no texto público da página Sobre (2026-12-16)
- [x] Preparar em branch isolada e PR draft a substituição, somente no texto renderizado da seção de apoio de `src/pages/sobre/index.astro`, do nome completo do recebedor por "Rodolfo Calado, fundador do 2ex-lab", mantendo a instrução de conferir o nome no aplicativo do banco antes de confirmar. QR Code, código Pix (payload), chave e âncora `#apoie` inalterados: em conta de pessoa física o Pix exibe o nome completo do titular na confirmação por regra do Banco Central.
- [x] Integrado à `main` pelo PR #100 (merge por `2exlab` em 17/12/2026 02:31 UTC; commit `ec2726d`). A página pública https://2exlab.github.io/sobre/ já exibe "Rodolfo Calado, fundador do 2ex-lab" e a instrução de conferência (leitura pública em 17/12/2026, America/Recife), evidenciando deploy posterior; o run de deploy correspondente não foi identificado nesta reconciliação. Nenhum dado Pix foi alterado.

### P1 — Página institucional do site alinhada à Identidade Textual v2.0 (2026-12-16)
- [x] Preparar em branch isolada e PR draft a atualização da página Sobre (`src/pages/sobre/index.astro`) conforme Identidade Textual v2.0 aprovada pelo fundador, D-029 (fundador como Gestor de Sistemas e UX Sênior, pergunta orientadora, privacidade familiar), D-030 (canal oficial no YouTube, segundas 19h + Short) e D-031 (site como biblioteca central; YouTube como distribuição audiovisual), preservando princípios editoriais, contato, apoio Pix/QR Code e a âncora `#apoie`; canais oficiais únicos: e-mail editorial e YouTube (@2exlab), com link do YouTube também na navegação de contato do rodapé (`src/layouts/BaseLayout.astro`), sem nenhuma outra rede social.
- [x] Integrado à `main` pelo PR #99 (merge por `2exlab` em 17/12/2026 02:17 UTC; commit `623c340`) e verificado na página pública https://2exlab.github.io/sobre/ em 17/12/2026 (biblioteca central, fundador Gestor de Sistemas e UX Sênior, canal oficial no YouTube e seção de apoio). O run de deploy correspondente não foi identificado nesta reconciliação.


### P1 — Arquitetura research-first e motor de pesquisa em quatro domínios (D-031, 2026-12-16)

- [x] Auditar `config/research-topics.json`, coletor, adaptadores, deduplicação, fila de revisão e workflows.
- [x] Expandir o cadastro único para os domínios A/B/C/D + interseções, com classificação, roteamento de provedores e referenciais normativos separados.
- [x] Testes offline de classificação/configuração/dedup e dry-run do coletor com mocks, sem tocar dados reais.
- [x] Integrado à `main` pelo PR #98 (merge por `2exlab` em 16/12/2026 22:00 UTC; commit `6aac797`). Isso não equivale ao primeiro ciclo real de coleta (item abaixo) nem a publicação editorial.
- [ ] Atualizar os paths de `.github/workflows/test-scientific-records.yml` para incluir `scripts/research_classification.py`, `tests/test_research_classification.py` e `config/research-topics.json` (push da integração GitHub retornou 403 para arquivo de workflow nesta PR; o workflow `build.yml` já roda todos os testes em PRs).
- [ ] Primeiro ciclo real (merge da D-031 já concluído): de coleta com a nova configuração e reavaliação de limite (15/tópico) e janela (30 dias).

### P1 — Editorial Master do YouTube v1.0 (D-030, 2026-12-16)
- [x] Reconciliar a proposta do fundador com as decisões vigentes (frequência 1/semana + hipótese 2/semana condicionada, D-029, padrão A1+B4, linha Pix, regras de Short/upload/créditos) por delegação expressa dele, criando `docs/youtube/EDITORIAL_MASTER.md` e registrando a D-030 em branch isolada e PR draft, sem alterar PR #93 (D-028), páginas públicas, artigos ou vídeos.
- [x] Revisão do fundador e merge da PR #97 (D-030) em 16/12/2026, sem deploy; deploy/publicação em gates separados.
- [ ] Após 30 dias de operação sob a D-030, avaliar indicadores e decidir, com estoque mínimo de 4 episódios aprovados, se a hipótese de 2 vídeos/semana vira meta.

### P1 — Posicionamento profissional do fundador: Sistemas, UX e Neurodiversidade (D-029, 2026-12-16)
- [x] Preparar em branch isolada e PR draft o documento canônico `docs/founder-professional-positioning.md`, o registro da D-029 e as referências cruzadas nos documentos operacionais/editoriais, sem alteração visual, de arquitetura, de artigos ou de vídeos.
- [x] Revisão humana concluída em 16/12/2026; fundador autorizou merge da PR #96. Deploy permanece em gate separado, sem autorização. Nenhuma publicação decorre desta decisão documental.
- [x] Merge da PR #96 concluído e página pública Sobre atualizada depois pelo PR #99, refletindo a descrição institucional D-029 (verificado publicamente em 17/12/2026).

### P1 — Menu mobile em uma linha rolável (2026-12-16)
- [x] Preparar em branch e PR draft o CSS do menu mobile em uma linha rolável (≤700px), preservando itens, URLs e desktop.
- [x] Integrado à `main` pelo PR #95 (merge por `2exlab` em 16/12/2026 16:49 UTC; commit `0f85aba`).
- [ ] Teste interativo em aparelho real (menu rolável, zoom 200%) não evidenciado nesta reconciliação; o merge não substitui essa verificação.

### P1 — Menu mobile: rótulo "Início" (2026-12-16)
- [x] Preparar em branch e PR draft a troca do rótulo do menu "Comece por aqui" por "Início", mantendo URL, título e conteúdo da página.
- [x] Integrado à `main` pelo PR #94 (merge por `2exlab` em 16/12/2026 16:36 UTC; commit `01225a2`); o código da `main` exibe o rótulo "Início" para `/comece-por-aqui/`.
### P1 — Reconciliação da fila de pull requests (15/12/2026)
- [x] Encerrar PR #87 como obsoleto; a logo SVG e os refinamentos estão integrados pelos PRs #88 e #89.
- [x] Abrir PR #93 em draft para reconciliar D-028, os modelos operacionais e a arquitetura de playlists.
- [x] Corrigir a falha inicial dos testes: o gerador não explicitava a expressão `visibilidade Privado` esperada pelo contrato; correção registrada no commit `7b596f88`.
- [x] CI no HEAD `3d7f3829`: testes científicos/editoriais e build do site concluídos com sucesso (workflows #103 e #746).
- [x] Auditoria de 15/12/2026 constatou que o fluxo canonizado na PR #93 (NotebookLM → BiepBop → vidIQ como importador/publicador) não corresponde ao fluxo real aprovado/executado em 14–15/12/2026; fundador aprovou a reconciliação documental para o fluxo verificado (D-028 reescrita).
- [x] PR #93 atualizada em 16/12/2026 sobre a main vigente (D-029/D-030 integradas), conflitos resolvidos preservando ambos os lados.
- [x] PR #93 integrada à `main` (merge por `2exlab` em 16/12/2026 18:10 UTC; commit `3ea49d9`); a D-028 está vigente na `main`, não mais reservada a PR em draft.
- [x] PR #82 encerrada como substituída em 15/12/2026, com justificativa documentada; o vídeo independente de artigo foi incorporado à D-028. Resta decidir a duração/formato do pacote “O Paradoxo da Dupla Excepcionalidade”.
- [ ] PR #83 permanece draft: a biblioteca de pacotes de áudio não está completa enquanto os textos integrais originais não forem recuperados.
- [ ] PR #86 permanece draft: pacote do Episódio 02 sobre processamento sensorial exige revisão humana antes de qualquer geração.
- [ ] PR #78 permanece draft: não alterar nem integrar mudanças de voz, template, render ou composição HyperFrames sem autorização específica; preservar exatamente o artefato já validado.
- [ ] PRs Dependabot #79–#81: revisar mudanças e checks antes de qualquer merge.
- [ ] PR #31 (GA4) permanece draft; não instalar rastreamento sem revisão de privacidade/consentimento.
- [ ] PR #75 permanece draft editorial (artigo `in-review`, base antiga e conflitos com a `main` atual — `mergeable_state: dirty` verificado em 17/12/2026); exige revisão científica/humana e atualização de branch antes de qualquer publicação.
- [ ] PRs #52/#53 permanecem draft: não integrar o inbox histórico; preservar dossiê/pacote autorais do #53 e reconstruir sobre descoberta nova.
- [x] PR #101 (plano de saneamento integral) integrada à `main` por `2exlab` em 18/12/2026 01:55 UTC (commit `24bf0f4`).
- [ ] PR #102 permanece draft (contraste do tema preto, RSS `dc:creator`, `docs/deployment.md`), com check `build` success; merge e deploy são gates separados do fundador.
- [ ] PR #104 permanece draft (lote B de saneamento: CI/pesquisa/SEO/UX), com check `build` success verificado em 17/12/2026; merge e deploy são gates separados do fundador.
- [ ] PR #105 permanece draft (lote C: esta reconciliação de governança), com check `build` success verificado em 17/12/2026; merge é gate separado do fundador.
- [ ] Issue #103 (mandato de execução continuada do Plano de Saneamento Integral) permanece aberta como registro do mandato; não autoriza merge, deploy ou publicação.
- [ ] Gate de agendamento YouTube pendente de decisão do fundador: reconciliar `docs/youtube/EDITORIAL_MASTER.md` §12 (agendamento após aprovação do episódio, sem nova pergunta) com `docs/youtube/WORKFLOW.md` §7 (autorização explícita da versão exata, incluindo data/hora). Não alterar o procedimento por inferência.

### P1 — Playlists do YouTube verificadas (14–15/12/2026)
- [x] Três playlists públicas criadas e verificadas em 14/12/2026: Descobertas científicas — https://www.youtube.com/playlist?list=PLEEzynsBjVkg (episódio Autismo e TDAH agendado); Tecnologia que inclui — https://www.youtube.com/playlist?list=PLYcNs-mVkMqU (IA v2 pública); O QUE É? — Glossário 2e & Neurodiversidade — https://www.youtube.com/playlist?list=PLAru4_QDo1j4 (pública, vazia, estreia prevista para jan/2027). *(Fotografia de 14/12/2026; superada quanto ao episódio agendado pelo estado verificado de 17/12/2026 na linha seguinte.)*
- [x] Estado verificado do canal em 17/12/2026 (leitura pública do canal e das playlists): vídeo de IA e episódio Autismo e TDAH (https://youtu.be/ACTU9UJq788) públicos e listados nas respectivas playlists após o horário agendado das 19h (UTC-3); O QUE É? pública e vazia. Os Shorts não têm ID/URL registrados e não foram confirmados publicamente nesta leitura; descrição/linha Pix/duração/legendas dos vídeos não foram confirmadas (página do vídeo retornou HTTP 429 e não foi repetida). Métricas de inscritos/visualizações sem fonte verificável não são registradas.
- [ ] Registrar ID/URL dos Shorts (IA e Autismo/TDAH) e confirmar associação a playlists, descrição e direcionamento ao vídeo principal/site, a partir do YouTube Studio ou de links fornecidos pelo fundador.
- [ ] Não editar/criar/reordenar playlists públicas sem autorização específica do fundador.


### P1 — GEO e linguagem simples (2026-12-15)
- [x] Preparar plano de GEO + linguagem simples (llms.txt, página "Comece por aqui", apoio Pix discreto) a partir da medição de 15/12/2026: Search Console com 0 cliques/0 impressões e sitemap reenviado aguardando leitura do Google.
- [x] Revisão humana do fundador e aprovação de merge em 15/12/2026, sem deploy.
- [x] Deploy da main executado no workflow #114 em 15/12/2026; jobs `build` e `deploy` concluídos com sucesso.
- [x] Verificação ao vivo em 15/12/2026, após o deploy #114: `/llms.txt`, `/comece-por-aqui/` e a página do tema TDAH conferidos no ar.
- [ ] Conferir o Search Console em 22/12/2026 (sitemap reenviado em 15/12/2026, aguardando leitura do Google; não reenviar repetidamente) e acompanhar impressões.

### P1 — Temas secundários e sincronia site × YouTube (quinta 17/12/2026)
- [x] Preparar em branch e PR draft o campo opcional `secondaryCategories`, preenchendo TDAH, Tecnologias assistivas/IA e Altas habilidades sem texto novo (temas vazios de 11 para 8) e adicionando o bloco "Assista à conversa" aos artigos de autismo/TDAH e IA × 2e.
- [x] Manter os 8 temas restantes visíveis "em expansão editorial" nesta mudança (menor alteração, reversível; ocultar seria mudança separada).
- [x] Revisão e aprovação do fundador em 15/12/2026; PRs #90 e #92 integrados à main.
- [x] Deploy #114 executado em 15/12/2026 e verificado ao vivo, incluindo a página do tema TDAH listando o artigo de autismo/TDAH.

### P1 — Terceira esteira audiovisual: tecnologia, acessibilidade e reviews responsáveis (D-024)
- [x] Registrar a diretriz editorial proposta em branch isolada: descoberta e avaliação crítica de IA, tecnologias assistivas, acessibilidade, design universal e UX inclusiva, subordinadas à missão científica do 2ex-lab.
- [x] Definir matriz mínima de avaliação, distinção entre teste prático/análise documental/demonstração do fornecedor, disclosure comercial, independência editorial e restrição de investimento zero.
- [x] Revisão humana do fundador e aprovação do PR documental; integração à main autorizada.
- [ ] Antes do primeiro episódio de review, selecionar uma necessidade concreta, verificar acesso gratuito e fontes independentes, preencher a matriz de avaliação e preparar pacote editorial; não comprar nem iniciar trial com cobrança.
- [ ] Validar no primeiro vídeo de review se a demonstração, as ressalvas, o disclosure e as alternativas estão claros; seguir a D-028 (upload inicial Privado pelo YouTube Studio, publicação só com autorização explícita).

### P0 — Publicação científica aprovada (2026-12-11)
- [x] Concluir revisão humana e aprovação editorial individual dos seis artigos preparados nesta rodada.
- [x] Integrar os quatro artigos de IA × 2e, coexistência autismo/TDAH, escala brasileira AH/SD + TDAH e processamento sensorial AH/SD + TDAH pelo PR #68.
- [x] Integrar o artigo sobre leitura e escrita na adolescência com altas habilidades e dislexia pelo PR #71.
- [x] Integrar o artigo sobre experiências escolares de adultos autistas com altas habilidades pelo PR #72.
- [x] Executar o workflow manual de deploy do GitHub Pages no commit `931a12e3753b4284c8cf1009dad0a525f7fe5ba9`; build e deploy concluídos com sucesso na execução [#48810812433](https://github.com/2exlab/2exlab.github.io/actions/runs/48810812433), incluindo validação das páginas/links internos e submissão do sitemap ao IndexNow.
- [x] Verificação externa pendente desde 11/12/2026 superada pelos deploys posteriores; em 15/12/2026 o deploy #114 foi verificado ao vivo (/llms.txt, /comece-por-aqui/, tema TDAH). Sem afirmação de verificação individual das seis URLs de 11/12.
- [ ] Executar nova descoberta real pelo workflow [Discover scientific literature](https://github.com/2exlab/2exlab.github.io/actions/workflows/discover-research.yml), selecionando `main` e clicando em **Run workflow**; o conector disponível não oferece `workflow_dispatch`.
 
### P0 — Fluxo audiovisual verificado (D-028, reconciliado em 15/12/2026)

- [x] Fluxo real aprovado/executado em 14–15/12/2026 registrado na D-028: pauta e pacote/dossiê com fontes verificadas (artigo opcional) → produção no padrão A1+B4 (vozes quentes/lentas, espectro em camadas reativo, fundo preto, "2ex-lab" e título no topo, 2560×1440, legendas SRT separadas revisadas, pronúncia "two ex lab", áudio em torno de -14 LUFS, abaixo de 15 minutos) + 1 Short derivado por episódio → revisão humana integral → upload inicial Privado pelo YouTube Studio → publicação/agendamento só com autorização explícita do fundador para a versão exata.
- [x] Papéis corrigidos: vidIQ = pesquisa, SEO, títulos, metadados e analytics (upload/publicação pelo vidIQ não comprovado); NotebookLM/Gemini Notebook = apoio opcional de roteiro/pesquisa; BiepBop = experimental, não obrigatório nem validado.
- [x] IA v2 pública (https://youtu.be/oiNVuz0Lrd8) e Short da IA público; episódio Autismo e TDAH (https://youtu.be/ACTU9UJq788) e seu Short agendados para 17/12/2026 às 19h (UTC-3), com legendas em português, tags e linha de apoio Pix (D-026). *(Registro histórico do agendamento; superado quanto ao episódio pela estreia confirmada na linha seguinte, e quanto aos Shorts pela pendência de ID/URL abaixo — Shorts não confirmados.)*
- [x] Estreia de 17/12/2026: episódio principal confirmado público no canal e na playlist Descobertas científicas em leitura pública posterior ao horário agendado.
- [ ] Conferir o Short do episódio (ID/URL, visibilidade, playlist e descrição); sem registro rastreável, permanece não confirmado.
- [ ] Verificação avançada do YouTube pendente (sem pressão sobre o fundador); enquanto pendente, comentário fixado, links clicáveis e vídeo relacionado do Short ficam bloqueados.
- [ ] Somente se o fundador quiser: teste controlado futuro da capacidade alegada de publicação pelo vidIQ (vídeo de teste Privado, custo em créditos registrado) antes de qualquer mudança de procedimento. Até lá, YouTube Studio é o procedimento de upload e agendamento.
- [ ] Decidir duração/formato do pacote “O Paradoxo da Dupla Excepcionalidade” (origem PR #82) dentro do limite abaixo de 15 minutos da D-028.
- [ ] Em cada episódio: retirar do ar = tornar Privado, nunca excluir; comentários só com aprovação do fundador; registrar o ciclo em `docs/youtube/VIDEO_LOG_TEMPLATE.md`.

**Histórico:** D-021 e as partes da D-025 que presumiam upload pelo vidIQ ficam como histórico com nota de substituição (D-028). O pacote NotebookLM do Episódio 01 é referência histórica; Video Overview não é etapa obrigatória.


### P0 — Esteira científica integrada ao NotebookLM (D-011)
- [x] Recuperar e confirmar o fluxo previamente acordado: Crossref/OpenAlex/PubMed/Europe PMC → seleção e deduplicação → dossiê científico → roteiro/prompt/fontes/direção visual → pacote único para NotebookLM → revisão humana.
- [x] Inspecionar e consolidar o estado real da automação de descoberta de literatura já existente, sem duplicar componentes — auditoria de 03/12/2026 consolidada; correções A–C integradas no PR #42 (merge commit `23672f525b5b8891b07a68bf8d9fe57ca753e669`). Limites e lacunas remanescentes registrados no CHANGELOG.
- [x] Revisar e aprovar a arquitetura da esteira e registrar a política conservadora D-014 (metadados, links e licenças verificadas; sem copiar abstracts/textos integrais) no PR #44.
- [x] Integrar a Fase A à `main` pelo PR #46 após rebase limpo: normalização, deduplicação, remoção preventiva de conteúdo protegido e 14 testes offline; CI e build do PR aprovados.
- [x] Implementar e validar a Fase A: normalização de DOI/PMID/PMCID/OpenAlex, deduplicação conservadora, remoção recursiva de campos protegidos, preservação editorial/proveniência e licenças apenas verificadas; 14 testes offline aprovados em Python 3.12 (execução [#47243598657](https://github.com/2exlab/2exlab.github.io/actions/runs/47243598657)). A integração foi concluída no PR #46, após a incorporação da arquitetura/D-014.
- [x] Implementar adaptadores PubMed e Europe PMC (Fase B): testes simulados, cache por consulta, limites de requisição, timeouts/retries e avisos independentes; somente metadados, sem abstracts/textos integrais.
- [x] Integrar a Fase B à `main` pelo PR #49 (merge `abb0e6b`); 27 testes offline, build do site e smoke test real dos dois provedores aprovados.
- [x] Executar smoke test real controlado: PubMed 2 registros, Europe PMC 2 registros; sem conteúdo protegido, sem licença não verificada e sem persistência (0 registros gravados). Execução [#47245397621](https://github.com/2exlab/2exlab.github.io/actions/runs/47245397621).
- [x] Ativar `additional_providers_enabled: true` após smoke test aprovado; adaptadores habilitados para a próxima execução agendada, mantendo limites e deduplicação.
- [x] Implementar seleção editorial por DOI exato ou status humano `selected-for-synthesis`, sem seleção parcial quando houver DOI inválido/ausente.
- [x] Enriquecer dossiês com DOI/PMID/PMCID/OpenAlex, proveniência, links, acesso/licença verificada e conflitos bibliográficos; preservar arquivos já editados e manter leitura, resultados e limitações como tarefas humanas.
- [x] Implementar gerador de pacote editorial Markdown compartilhado por pauta, com metadados, identificadores, proveniência, links, licenças verificadas, matriz de afirmações rastreáveis e estruturas distintas para artigo e vídeo; sem abstracts/textos integrais de terceiros (PR #50, integrado em 2026-12-04).
- [x] Executar descoberta real controlada: inbox de 229 registros (OpenAlex 142, PubMed 54, Europe PMC 65 retornados; sem warnings), run [#47248641894](https://github.com/2exlab/2exlab.github.io/actions/runs/47248641894). A pesquisa Lesecq (2026) ficou fora da janela de 30 dias e entrou por backfill editorial manual no PR #53; não foi apresentada como descoberta automática.
- [x] Selecionar editorialmente a pesquisa Lesecq et al. (2026), DOI 10.1002/dys.70050, e revisar a amostra/dossiê e o pacote audiovisual.
- [x] Executar o ponto de entrada real do gerador com os metadados selecionados de Lesecq; validar DOI/PMID/PMCID, proveniência, links, licença não verificada, conflito entre datas, ausência de conteúdo protegido e portões de publicação. Teste de integração aprovado na suíte de 39 testes e build do PR #60: [execução #47259879103](https://github.com/2exlab/2exlab.github.io/actions/runs/47259879103).
- [x] Corrigir o gerador para preservar conflitos bibliográficos no pacote; o conflito entre publicação online (2026-10-15) e fascículo (2026-11) não pode desaparecer.
- [x] Implementar o sincronizador local para a API oficial Gemini Notebook: envia apenas o pacote autoral e o artigo próprio do 2ex-lab; dry-run por padrão; sem token em GitHub Actions; D-014 preservada (PR #60).
- [x] Não executar a configuração OAuth nem a sincronização por API no fluxo audiovisual atual (D-028); NotebookLM é apenas apoio opcional de roteiro/pesquisa.
- [x] Registro histórico: à época da D-021, previa-se gerar o vídeo na interface do Gemini Notebook; substituído pela produção no padrão A1+B4 da D-028.
- [x] Registrar revisão humana e autorização explícita como portões obrigatórios; execução de cada episódio permanece na tarefa P0 da D-028 acima.
- [x] Garantir que o mesmo conjunto de dossiês e fontes alimente artigo e vídeo por meio de um pacote Markdown único, sem duplicar a pesquisa.
- [x] Manter revisão humana e autorização explícita antes de qualquer publicação; o pacote e o workflow não publicam nem agendam conteúdo.


### P0 — Posicionamento editorial D-008
- [x] Aprovação do fundador para ampliar o posicionamento à interseção entre ciência, tecnologia, saúde, acessibilidade e experiência humana.
- [x] Atualizar protocolo mestre, contexto, instruções de agentes e políticas editoriais em PR isolado (#34).
- [x] Revisão técnica interna: conferir escopo, limites clínicos, histórico decisório, arquivos alterados e relação com `main`.
- [x] Revisão humana do fundador e autorização explícita para integrar o PR #34; integração concluída em 2026-12-03 (commit `896ebdcc800c0245274510f23d5e6104d01c04f3`).
- [ ] Avaliar separadamente se categorias, navegação, páginas institucionais e pauta de conteúdo precisam de adaptação; nenhuma alteração pública adicional está autorizada por esta decisão documental.

### P0 — Sistema de instruções e continuidade
- [x] Criar MASTER_PROMPT.md e AGENTS.md.
- [x] Criar PROJECT_CONTEXT.md, DECISIONS.md, TASKS.md e CHANGELOG.md.
- [x] Abrir PR, validar e integrar à branch principal.
- [x] Confirmar os seis arquivos na branch main.
- [x] Confirmar build e deploy de GitHub Pages no commit de integração.

### P1 — Auditoria UX, acessibilidade e produto
- [x] Inspecionar layout compartilhado, homepage, páginas editoriais, navegação e workflows.
- [x] Conferir responsividade declarada e pontos de quebra no código.
- [x] Calcular contraste das paletas claro, preto e sépia; todos os pares de texto excedem WCAG AA.
- [x] Conferir controles globais, estados ARIA, foco visível, skip link e redução de movimento no código.
- [x] Conferir links, busca, categorias, tags, arquivo e páginas institucionais por inspeção do repositório.
- [x] Conferir o payload Pix copiado e validar o checksum CRC16.
- [x] Registrar resultados e limites em docs/ux-audit-2026-12-02.md.
- [ ] Teste físico final: navegação em celular/desktop e leitura do QR SVG com aplicativo bancário (sem pagamento).
- [x] Remover o e-mail pessoal da página Sobre após autorização expressa do editor; manter apenas o contato institucional 2exlab.br@gmail.com.

### P1 — Integridade editorial e científica
- [x] Confirmar metadados de revisão humana nos dez artigos publicados.
- [x] Conferir existência, título, DOI e tipo editorial das fontes centrais e referências bibliográficas listadas no relatório da auditoria.
- [x] Confirmar a distinção editorial entre artigos revisados por pares, estudos originais, revisões, meta-análises e tendências.
- [x] Confirmar que a pauta derivada de tendência registra fonte e data e não é tratada como evidência científica.
- [ ] Fazer auditoria frase a frase quando cada artigo for atualizado ou republicado; metadados corretos não substituem essa leitura.

### P1 — SEO e indexação
- [x] Confirmar no código canonical, metadados sociais, robots, sitemap e RSS.
- [x] Conferir a lógica de inclusão de artigos publicados e URLs canônicas no sitemap.
- [ ] Conferir cobertura/indexação no Search Console em 22/12/2026 (sitemap reenviado em 15/12/2026, aguardando leitura); Bing Webmaster Tools sem data definida.

### P1 — Higiene de pull requests e governança
- [x] Encerrar PRs #23 e #24 como supersedidos: as regras de tendências, metadados e revisão humana já estão na `main`.
- [x] Converter PR #31 (GA4) em draft; não integrar sem avaliação de privacidade/consentimento e autorização do fundador.
- [ ] Executar a descoberta real corrigida pela interface do GitHub Actions; o conector não oferece `workflow_dispatch`. PR #52 (inbox de 07/12) foi convertido em draft por estar desatualizado em relação ao PR #65; PR #53 permanece draft e baseado na branch histórica do #52. Não integrar nenhum dos dois inboxes. Depois da nova descoberta, reconciliar PR #53 preservando somente dossiê/pacote autorais.
- [ ] Manter PR #63 em draft e adiar qualquer avaliação, renderização ou upload do MP4 até nova solicitação do fundador.

### P2 — Automação e distribuição
- [ ] Mapear workflows, gatilhos, permissões, limites e riscos de custo.
- [ ] Verificar descoberta de literatura aberta e limites das fontes utilizadas.
- [x] Definir pipeline de preparação sem publicação científica automática não aprovada.
- [x] Definir reaproveitamento para YouTube/NotebookLM sem dependências pagas.

### P2 — Sustentabilidade
- [x] Conferir payload Pix e checksum do código apresentado na página.
- [ ] Testar leitura óptica do QR em aparelho físico; não realizar pagamento de teste.
- [x] Manter monetização discreta, voluntária e subordinada à independência editorial.

### P1 — Distribuição, monetização ética e participação (D-023, 2026-12-11)

- [x] Recuperar o estado do Search Console, GA4 e YouTube em 11/12/2026: 0 cliques/impressões GSC nos últimos 28 dias; URLs prioritárias desconhecidas pelo Google; GA4 configurado administrativamente, mas sem tag no site; canal @2exlab ainda sem vídeos públicos naquela data (fotografia histórica, superada em 14–15/12/2026).
- [x] Manter PR #31 (GA4) em draft; não instalar rastreamento sem revisão de privacidade/consentimento.
- [x] Criar biblioteca /recursos/ com recursos de acessibilidade documentados oficialmente, sem comissão, e espaço dinâmico para recomendações ligadas a artigos publicados; ampliar schema para registrar adequação, acessibilidade, privacidade, custo, limitações e evidência.
- [x] Pesquisar três conjuntos de recursos gratuitos/nativos (Android Reading mode, Windows 11 Accessibility, iPhone Speak Screen/Selection), registrar requisitos, limites e privacidade em docs/resource-evaluation.md; não atribuir eficácia clínica nem declarar testes práticos não realizados.
- [x] Criar /participar/ com sugestões por e-mail e RSS, sem formulário, cadastro ou comentários.
- [x] Criar /privacidade/ com descrição factual dos dados e recursos atualmente presentes.
- [x] Adicionar CTA de participação, compartilhamento Bluesky e cópia de link nos artigos; adicionar links institucionais e novas rotas ao sitemap.
- [x] Registrar baseline e rotina mínima em docs/distribution-measurement.md; atualizar política de monetização e padrão Evergreen.
- [x] CI do PR validado na execução #633 (commit 63125cad): testes offline, Astro/TypeScript, build e validação de páginas/links internos concluídos com sucesso.
- [x] Integrar PR #76 por squash em 2026-12-11 (merge commit `190480c7d283ff29f4d4e63933948612d9a403d2`); build da `main` aprovado na execução [#48840990398](https://github.com/2exlab/2exlab.github.io/actions/runs/48840990398). O deploy posterior da main foi executado no workflow #114 em 15/12/2026 e verificado ao vivo.
- [ ] Revisão interativa final do conteúdo, leitura em dispositivo móvel e navegação por teclado/contraste (deploy #114 já executado e verificado ao vivo em 15/12/2026; esta revisão não bloqueia retroativamente aquele deploy).
- [x] Sitemap reenviado ao Search Console em 15/12/2026 (status ainda “couldn't fetch” minutos depois; Google ainda não havia lido).
- [ ] Conferir o Search Console em 22/12/2026; não reenviar o sitemap repetidamente.
- [ ] Reinspecionar homepage, páginas centrais e artigos prioritários após a conferência de 22/12/2026 e o processamento do sitemap pelo Google.
- [x] Pesquisar programas de afiliados compatíveis com Brasil: Awin (inscrição publisher gratuita, programas individuais sujeitos a aprovação), Amazon Associados (três vendas qualificadas em 180 dias; adiar candidatura) e Hotmart (cadastro gratuito, seleção de produtos exige diligência reforçada). Relatório em docs/affiliate-programs-research.md; nenhuma conta ou dado financeiro foi enviado.
- [ ] Após indexação e sinais iniciais de audiência, reavaliar a candidatura à Awin e programas específicos; não aderir a produtos genéricos.
- [ ] Selecionar os primeiros recursos apenas após avaliação individual de utilidade, evidência, acessibilidade, privacidade, custo e alternativas; não inventar recomendações ou links comissionados.
- [ ] Validar demanda antes de desenvolver produtos digitais próprios ou publicar ofertas de serviços; manter serviços clínicos fora do escopo.
- [ ] Atualizar o baseline mensal após surgirem dados orgânicos; vídeos públicos/agendados já existem (14–15/12/2026) e nenhuma publicação audiovisual ocorre sem seguir a D-028.

## Bloqueios e dependências
- Qualquer mudança com custo depende de autorização expressa.
- Publicação de conteúdo científico depende de revisão e aprovação humana.
- Alterações de produção devem ocorrer por PR e testes automatizados; não exigir preview público.
- Decisões sobre exposição de dados pessoais exigem aprovação do editor.
- Testes reais em dispositivos devem ser distinguidos de inspeção estática do código.

## Atualização
Ao iniciar uma tarefa, atualize seu status com base em evidência. Ao concluir, registre o resultado e o link/commit correspondente. Mantenha este quadro curto, sem duplicar o histórico detalhado do CHANGELOG.md.


### P1 — Segurança e integridade da cadeia de desenvolvimento
- [x] Atualizar `actions/checkout` de v4 para v7 nos seis workflows pelo PR #39 (squash `e8ab8053344adae66267b30c3dedea4aa3f61ca3`); CI do PR aprovado na execução [#48360627591](https://github.com/2exlab/2exlab.github.io/actions/runs/48360627591); a validação da `main` já contendo o merge passou no build [#563](https://github.com/2exlab/2exlab.github.io/actions/runs/48802002423).
- [x] Atualizar `actions/deploy-pages` de v4 para v5 (PR #37, merge `d8ce1048f74c293804eda47b310d23f803b3fb69`) e `peter-evans/create-pull-request` de v7 para v8 (PR #38, merge `e755db4c61189151f24678823f8d52cd1db0f13c`); build pós-merge da `main` #568 aprovado. O uso real das duas Actions permanece a validar em execução de deploy/discovery.
- [x] Remover a lógica residual de preview de PR da rota pública de pesquisas; somente artigos `published` geram rotas. PR #66 integrado e build #557 aprovado.
- [ ] Gerar e validar um `package-lock.json` genuíno em ambiente com npm/rede disponíveis; só então avaliar `npm ci`, Dependabot npm e auditoria npm. Tentativa de clone nesta sessão falhou por resolução DNS de `github.com`; não fabricar o lockfile manualmente.
- [ ] Confirmar na conta e no repositório o estado de Dependency graph, Dependabot alerts, Dependabot security updates, secret scanning, push protection e CodeQL; a tela global compartilhada não comprova o estado do repositório.
- [x] Confirmar presença de `SECURITY.md` e `.github/dependabot.yml`; `package-lock.json` permanece ausente.
- [x] Preparar SECURITY.md com canal privado institucional e escopo proporcional à arquitetura estática.
- [x] Configurar Dependabot semanal para GitHub Actions, com limite de três PRs abertos.
- [ ] Avaliar CodeQL sem duplicar eventual configuração padrão habilitada pelo GitHub.
- [ ] Revisar permissões e referências das Actions em todos os workflows.
- [x] Validar configuração por PR: build do PR #36 concluído com sucesso (workflow #294); integração ainda depende da validação final.
- [ ] Reavaliar antispam e verificação de arquivos caso o site passe a aceitar dados ou uploads de visitantes.


### P2 — Diretriz e primeiro ciclo audiovisual (D-010, histórico)
- [x] Registrar diretriz audiovisual integrada à D-008, com pesquisa, narrativa, linguagem visual, acessibilidade, ferramentas e revisão humana.
- [x] Fila inicial do primeiro ciclo superada pela operação real de 14–15/12/2026 (IA v2 pública + Short; Autismo e TDAH + Short agendados) sob a D-028; os passos genéricos de pauta/dossiê/roteiro/revisão/autorização valem por episódio na tarefa P0 da D-028. Podcast/Spotify não iniciado.

### P0 — Aplicação editorial do princípio ciência ↔ tecnologia (D-012)

- [x] Registrar como diretriz permanente o paralelo entre ciência e tecnologia quando pertinente, com recomendações não invasivas e centradas nas pessoas.
- [x] Delimitar a perspectiva profissional do fundador em UX, gestão de sistemas e tecnologia, separando-a de evidência científica e autoridade clínica.
- [ ] Aplicar a diretriz ao próximo ciclo editorial (artigos e audiovisual), com revisão de evidências, limitações, acessibilidade, privacidade, custos e alternativas não digitais.
- [ ] Revisar páginas institucionais e modelos editoriais para incorporar a perspectiva profissional apenas onde agregue valor, sem alterar conteúdo público sem revisão e autorização.

### P1 — Episódio 01 audiovisual: direção de arte e correção final

- [x] Definir a direção de arte-base: azul-marinho profundo, azul-petróleo, âmbar; estética editorial científica minimalista e sofisticada; continuidade visual baseada na imagem-mestra do fundador.
- [x] Registrar regras de consistência visual e acessibilidade em docs/audiovisual-editorial.md.
- [x] Registrar o estado de continuidade conhecido da versão de trabalho (2min19s, 1920×1080, narração em português; registro histórico, artefato não revalidado neste ambiente) em docs/video-ep01-production.md.
- [x] Item do artefato antigo do Episódio 01 superado pelo padrão aprovado A1+B4 (fundo preto, espectro em camadas) da D-028; não retomar o MP4 antigo sem pedido do fundador.
- [x] Confirmar a fonte e o contexto dos percentuais 60% e 7%: Maki et al. (2026), proporção de estudos revisados, não prevalência populacional. Sincronização final de fala/imagem/legenda permanece pendente.
- [ ] Extrair códigos HEX e características exatas de traço, geometria, textura e tipografia da imagem-mestra quando o arquivo estiver disponível no pacote de produção.
- [x] Revisão/aprovação daquele artefato antigo superadas; revisão humana e autorização explícita valem por episódio na D-028.

### P1 — NotebookLM: Episódio 01
- [x] Consolidar em um único pacote Markdown a pauta, dossiê de evidências, roteiro falado inicial, direção de arte e prompt do Video Overview: docs/notebooklm-ep01-source-pack.md.
- [x] Incluir quatro revisões científicas com DOI/URLs e limites de generalização; contextualizar os percentuais 60% e 7% como proporções de estudos da revisão de Maki et al. (2026).
- [x] Fila histórica encerrada: NotebookLM é apoio opcional de roteiro/pesquisa e Video Overview não é etapa do fluxo (D-028); não importar fontes nem gerar vídeo por esse caminho sem pedido específico do fundador.


### P0 — Integridade dos metadados da descoberta (2026-12-09)
- [x] Corrigir a filtragem de datas futuras em OpenAlex, PubMed, Europe PMC, Crossref e registros já existentes; registrar quantos registros foram descartados (PR #65, integrado).
- [x] Normalizar PMCID retornado pelo PubMed quando o campo incluir rótulos adicionais e rejeitar identificadores que sejam apenas NIHMS (PR #65, integrado).
- [x] Atualizar a descrição do workflow para refletir OpenAlex, PubMed e Europe PMC, com Crossref como enriquecedor (PR #65).
- [x] Atualizar a documentação técnica para refletir a precedência operacional da D-021 sobre a integração histórica Gemini Notebook API (PR #65).
- [x] Validar a suíte científica e o build no PR #65; ambos aprovados. Build da main após integração em validação na execução #554.
- [ ] Executar manualmente nova descoberta real pelo [workflow Discover scientific literature](https://github.com/2exlab/2exlab.github.io/actions/workflows/discover-research.yml) e revisar datas descartadas, PMCID normalizados, warnings, deduplicação e preservação editorial. A integração disponível não oferece disparo de workflow; requer um clique do responsável em **Run workflow**.
- [ ] Reconciliar o PR #53 após nova descoberta: preservar dossiê e pacote de Lesecq, sem incorporar o inbox histórico de 230 registros; alinhar metadados e validar a geração automatizada.
- [ ] Analisar o material suplementar do estudo Lesecq e resolver/registrar as divergências numéricas antes de qualquer nova edição do artigo. A versão publicada deve permanecer sem recomendação de ponto de corte.


### P0 — Novas pautas científicas (2026-12-11)
- [x] Avaliar a revisão de escopo sobre IA e estudantes 2e (Alsamiri, 2026): dois estudos elegíveis, com limitações de busca em base única e triagem por um revisor; evitar promessas de eficácia.
- [x] Complementar a pauta de IA com o artigo teórico Ronksley-Pavia & Munro (2026), DOI 10.3390/educsci16070990, publicado antes da busca ERIC da revisão de Alsamiri e não citado por ela; classificar como quadro conceitual, sem evidência de intervenção ou eficácia.
- [x] Confirmar que a revisão sistemática sobre intervenções para estudantes autistas com altas habilidades (Radhakrishnan et al., 2026) já está coberta por artigo publicado em 28/11; não criar duplicata.
- [x] Avaliar a revisão narrativa estruturada sobre coexistência entre autismo e TDAH (Adamou, 2026) e o estudo primário EPINED (Canals et al., 2024), preservando a distinção entre triagem, diagnóstico e registros.
- [x] Avaliar estudo psicométrico brasileiro de Ogeda & Omote (2026), DOI 10.1590/1980-54702026v32e0084; registrar limites de amostra regional, ausência de normas nacionais e impossibilidade de uso diagnóstico isolado.
- [x] Avaliar estudo Johnson-Constantin et al. (2026), DOI 10.1177/00169862261448142, sobre altas habilidades, TDAH e processamento sensorial; registrar que o estudo excluiu TEA, usou relatos parentais e encontrou interação específica em registro sensorial.
- [x] Preparar quatro artigos internos, cinco dossiês científicos (incluindo fonte conceitual contextual), quatro pacotes editoriais na branch `editorial/research-drafts-ai-2e-adhd-autism-2026-12-11`; artigos mantidos em `editorialStatus: in-review`, sem rotas públicas. PR #68 draft; build anterior #578 aprovado e validação do HEAD atualizado pendente.
- [x] Revisão humana e aprovação editorial dos artigos concluídas em 11/12/2026, com integração (PRs #68, #71 e #72) e deploy executados; itens superados. D-022 registra delegação condicional, sem revogar D-002.


### P1 — Documentação canônica do YouTube (D-028)
- [x] Criar docs/youtube/ com regras editoriais/visuais, fluxo, modelo de pacote e registro por vídeo.
- [x] Atualizar o formato para audiocast minimalista no padrão A1+B4, com áudio como protagonista e duração inferior a 15 minutos.
- [x] Reconciliar a documentação com o fluxo verificado (D-028, 15/12/2026): produção A1+B4 + Short, upload inicial Privado e agendamento pelo YouTube Studio, vidIQ como pesquisa/SEO/metadados/analytics.
- [x] PR #93 integrada à `main`; docs/youtube/ e PLAYLISTS.md estão na `main` alinhados à D-028, ressalvada a divergência de gate de agendamento registrada acima, pendente de decisão do fundador.
- [ ] Publicar/agendar somente após autorização explícita específica para a versão exata.


### P1 — Apoio voluntário nas descrições do YouTube (D-026)
- [x] Confirmar que a página Sobre já exibe o QR Code Pix e oferece cópia do código.
- [x] Definir link canônico para a descrição: https://2exlab.github.io/sobre/#apoie.
- [x] Integrar a regra documental pelo PR #85 à main (commit `d6185902e5ce9a48fcfab2cfdd99de3e038e4102`).
- [x] Linha de apoio Pix aplicada no episódio Autismo e TDAH agendado para 17/12/2026.
- [ ] Aplicar e conferir o link na descrição de cada novo vídeo/Short, antes de qualquer autorização de publicação.


### P1 — Identidade visual: símbolo oficial no site (D-027)
- [x] Preparar símbolo vetorial SVG com transparência a partir da referência enviada pelo fundador.
- [x] Substituir wordmark do cabeçalho e rodapé e atualizar o favicon na branch isolada.
- [x] Registrar uso, acessibilidade e arquivos canônicos no sistema de design e DECISIONS.md.
- [x] Validar build do PR (GitHub Actions #714), conferir favicon, cabeçalho/rodapé nos três temas e revisar responsividade visual com o fundador.
- [x] Integrar PR #88 à `main` após autorização explícita (commit `03724d0a0e687ad660d123384aacc5fd7b7f99ef`).
- [x] Confirmar build e deploy do GitHub Pages no run #112 (15/12/2026); jobs `build` e `deploy` concluídos com sucesso. Gatilho `push` temporário removido após a publicação; deploy voltou a ser exclusivamente manual.


### P1 — Ajustes de cabeçalho e acessibilidade (2026-12-15)
- [x] Ajustar a logo do cabeçalho para 40 × 40 px, equivalente à altura do botão Acessibilidade.
- [x] Fechar o painel de acessibilidade ao clicar fora ou pressionar Escape, devolvendo o foco ao controle de abertura no fechamento por teclado.
- [x] Ajustar o enquadramento do favicon oficial para ampliar a área ocupada pelo símbolo em tamanhos pequenos, preservando desenho, cores e transparência.
- [x] Validar o build do HEAD do PR #89: GitHub Actions #729, incluindo diagnósticos Astro/TypeScript, build Astro e validação de páginas/links internos.
- [x] Receber aprovação do fundador para a prévia visual estática desktop/mobile.
- [x] Integrar o PR #89 à `main` por squash em 2026-12-15 (commit `bf3c971ba8c93276036499f91da7946381eb5f9c`).
- [ ] Realizar revisão interativa final do comportamento no navegador; a prévia estática e o build não substituem teste funcional em ambiente executável.
- [x] O deploy posterior da main foi executado no workflow #114, incluindo as alterações integradas após o PR #89; build e deploy concluídos com sucesso.
- [x] Rotas verificadas ao vivo em 15/12/2026 após o deploy #114 (/llms.txt, /comece-por-aqui/, tema TDAH).
- [ ] Revisão interativa final em navegador/dispositivo móvel; o sucesso do workflow não substitui essa verificação.


## 2026-12-18 — Conclusão das PRs de validação visual e saneamento

- [x] Receber aprovação visual do fundador para o escopo das PRs #102 e #104 (temas claro/preto/sépia, contraste, navegação, links e busca).
- [x] Integrar PR #102 por squash: commit `5525d02648fad5844c6ef76c50500e915b949327`; build da `main` aprovado na execução [#50218464188](https://github.com/2exlab/2exlab.github.io/actions/runs/50218464188).
- [x] Resolver o conflito surgido na PR #104 após #102, preservando a correção do tema preto e a remoção do `aria-label` redundante; PR #104 fechada como substituída, sem apagar branch/histórico.
- [x] Reaplicar o escopo técnico da PR #104 sobre a nova `main` na PR #107; build e contrato de metadados aprovados antes do merge (runs [#50218629038](https://github.com/2exlab/2exlab.github.io/actions/runs/50218629038) e [#50218629032](https://github.com/2exlab/2exlab.github.io/actions/runs/50218629032)).
- [x] Integrar PR #107 por squash: commit `c4b9cfdf90404dd875e4dbc86d6d0cd9e343591b`; build pós-merge da `main` aprovado na execução [#50218723988](https://github.com/2exlab/2exlab.github.io/actions/runs/50218723988).
- [ ] Regenerar a fila de descoberta científica após a correção de proveniência estar na `main`; a fotografia antiga da PR #52 contém 479 registros sem proveniência e não deve alimentar sínteses editoriais.
- [ ] Resolver o bloqueio de permissão para os paths de `.github/workflows/test-scientific-records.yml`; não contornar o 403 nem alterar permissões sem autorização.
- [ ] Executar deploy manual somente após autorização específica e validar o site publicado. Nenhum deploy foi executado nesta etapa.


## 2026-12-18 — Conclusão das PRs de validação visual e saneamento

- [x] Receber aprovação visual do fundador para o escopo das PRs #102 e #104 (temas claro/preto/sépia, contraste, navegação, links e busca).
- [x] Integrar PR #102 por squash: commit `5525d02648fad5844c6ef76c50500e915b949327`; build da `main` aprovado na execução [#50218464188](https://github.com/2exlab/2exlab.github.io/actions/runs/50218464188).
- [x] Resolver o conflito surgido na PR #104 após #102, preservando a correção do tema preto e a remoção do `aria-label` redundante; PR #104 fechada como substituída, sem apagar branch/histórico.
- [x] Reaplicar o escopo técnico da PR #104 sobre a nova `main` na PR #107; build e contrato de metadados aprovados antes do merge (runs [#50218629038](https://github.com/2exlab/2exlab.github.io/actions/runs/50218629038) e [#50218629032](https://github.com/2exlab/2exlab.github.io/actions/runs/50218629032)).
- [x] Integrar PR #107 por squash: commit `c4b9cfdf90404dd875e4dbc86d6d0cd9e343591b`; build pós-merge da `main` aprovado na execução [#50218723988](https://github.com/2exlab/2exlab.github.io/actions/runs/50218723988).
- [ ] Regenerar a fila de descoberta científica após a correção de proveniência estar na `main`; a fotografia antiga da PR #52 contém 479 registros sem proveniência e não deve alimentar sínteses editoriais.
- [ ] Resolver o bloqueio de permissão para os paths de `.github/workflows/test-scientific-records.yml`; não contornar o 403 nem alterar permissões sem autorização.
- [ ] Executar deploy manual somente após autorização específica e validar o site publicado. Nenhum deploy foi executado nesta etapa.
