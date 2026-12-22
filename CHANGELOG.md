## 2026-12-22 — SEO/GEO/AEO: entidade, og:image, llms.txt dinâmico (PR draft)

- Pedido do fundador: ser encontrado primeiro em busca, busca generativa e motores de resposta, sem promessa de ranking e com custo zero.
- Grafo de entidade (Organization + Person fundador + WebSite, `@id` estáveis, `sameAs` YouTube/X/GitHub) em toda página; schema duplicado da home removido.
- `og:image` 1200×630 (`/og-2exlab.png`, gerado no build) e Twitter `summary_large_image`; hreflang pt-BR/x-default.
- Artigo: schema enriquecido (`abstract` do resumo simples, `reviewedBy`, áudio, imagem) + BreadcrumbList. `/comece-por-aqui/`: FAQPage das perguntas visíveis.
- `/llms.txt` passa a ser gerado da coleção (todos os artigos por tema, orientação de citação); `public/llms.txt` estático removido.
- robots.txt libera explicitamente crawlers de IA; sitemap com `lastmod` nos hubs (temas com 1 artigo seguem noindex fora do sitemap, por desenho); fontes enxutas (Montserrat e Inter 500 removidos, sem uso).
- Rotina e checklist em `docs/seo-geo-aeo.md`. Preparado em PR para revisão do fundador: sem merge nem deploy nesta etapa.

## 2026-12-22 — Meta tag de validação do canal Lomadee

- Adicionada `<meta name="lomadee" content="2324685" />` ao `<head>` do layout base (`src/layouts/BaseLayout.astro`), para validação do canal do 2ex-lab no cadastro de afiliado Lomadee feito pelo fundador. Nenhuma outra alteração.

## 2026-12-22 — Seção /recursos/ vira biblioteca evergreen em 4 categorias (PR draft)

- A pedido do fundador, /recursos/ passa a se organizar em autorregulação sensorial, informações e conhecimento, tecnologias assistivas e IA, cada item com por que ajuda, para quem e limites, sem promessa clínica.
- Primeira versão só com itens gratuitos/referência (myNoise, Cartilha W3C + COGA, leitores de tela, VLibras, Leitura Imersiva, IA como apoio executivo, ditado por voz, legendas automáticas), cartões próprios pastel com texto alternativo e lazy loading; nenhum link comercial.
- Estrutura pronta para itens de afiliado futuros (selo "Link de afiliado", rel sponsored, disclosure), que só entram com comissão/link confirmados e aprovação do fundador na versão exata.
- /recursos/ incluída no public/llms.txt.
- Correção de layout a pedido do fundador (22/12/2026): cartões ocupam toda a largura útil da página (até 1180px), grade responsiva lado a lado (celular 1 coluna em largura total, tablet 2, desktop 3; categoria com 1 item se encaixa ao lado de outra categoria em vez de ocupar a linha inteira sozinha) e nenhum texto sai do cartão (quebra controlada, sem overflow horizontal); texto dos cartões SVG reduzido com margem interna.
- Preparado em PR draft para revisão do fundador: sem merge, deploy ou publicação nesta etapa.

## 2026-12-20 — Link do X no rodapé, na página Sobre e no llms.txt (PR draft)

- A pedido do fundador, o perfil complementar de distribuição no X (https://x.com/2exlab) passa a ser linkado no rodapé global (`src/layouts/BaseLayout.astro`, ao lado do YouTube), na seção de contato da página Sobre e em `public/llms.txt` (com o YouTube, para consistência).
- Nenhum outro perfil ou rede social adicionado; sem rastreamento, custo ou alteração editorial.
- Preparado em PR draft para revisão do fundador: sem merge, deploy ou publicação nesta etapa.

## 2026-12-18 — Resumo em linguagem simples vira padrão do blog (D-032)

- Botão expansível "Resumo em linguagem simples" no ar nas 18 postagens publicadas (piloto PR #111, expansão PR #112, deploy #121).
- D-032 registrada: resumo pré-gerado com apoio de IA, revisado pelo fundador, sem IA ao vivo, API ou custo; formato e regras em `docs/content-authoring.md`.
- Schema de conteúdo passa a exigir `resumoSimples` para postagens `approved`/`published`.

## 2026-12-18 — Fechamento factual do saneamento (PRs #105/#102/#107/#108)

- PR #105 integrada por `2exlab` (squash `ce6bd9f`), PR #102 integrada após aprovação visual registrada (squash `5525d02`), PR #104 fechada sem merge como substituída pela PR #107 (squash `c4b9cfd`) e PR #108 integrada (squash `8a3a224`), levando a `main` a `8a3a224`.
- PR #106 permanece open/draft sobre base antiga (`ce6bd9f`), em conflito com a `main` atual; não deve ser mergeada como está. Destino é decisão do fundador.
- Primeiro ciclo real do Research Engine: 654 registros na PR #52, 479 sem `provenance` antes da correção da #107; fila antiga bloqueada para síntese até regeneração/auditoria.
- Nenhum deploy, publicação, gasto ou alteração administrativa nesta reconciliação. Entradas abaixo são fotografia da época quando divergirem deste estado.

## 2026-12-17 — Reconciliação factual de governança (PRs #93–#105, Issue #103 e estreia YouTube)

- Registro de estado, sem reescrever as entradas históricas abaixo: PRs #93 (D-028), #94 (rótulo "Início"), #95 (menu mobile rolável), #96 (D-029), #97 (D-030), #98 (D-031), #99 (página Sobre Identidade Textual v2.0) e #100 (nome curto do recebedor Pix no texto) foram integradas à `main` por `2exlab` entre 16 e 17/12/2026 (UTC); a PR #101 (plano de saneamento integral) foi integrada em 18/12/2026 01:55 UTC, levando a `main` a `24bf0f4`. Entradas anteriores que descrevem esses itens como "PR draft" são fotografia da época e estão superadas quanto ao estado de integração.
- A página pública https://2exlab.github.io/sobre/ já exibe a Identidade Textual v2.0, o canal oficial no YouTube e "Rodolfo Calado, fundador do 2ex-lab" (leitura pública em 17/12/2026, America/Recife), evidenciando deploy posterior aos merges #99/#100; o run de deploy correspondente não foi identificado nesta reconciliação e nenhum dado Pix foi alterado.
- YouTube: leitura pública do canal @2exlab e das três playlists em 17/12/2026 confirmou os vídeos de IA e Autismo e TDAH públicos e listados nas respectivas playlists após a estreia agendada das 19h (UTC-3), e O QUE É? pública e vazia. Shorts sem ID/URL registrados permanecem não confirmados; descrição/linha Pix/duração/legendas não foram confirmadas (HTTP 429 na página do vídeo, sem repetição). Nenhuma edição, publicação ou agendamento foi feito nesta reconciliação.
- PRs #102 (contraste do tema preto, RSS `dc:creator`, `docs/deployment.md`), #104 (lote B de saneamento) e #105 (lote C, esta reconciliação) permanecem draft, com check `build` success verificado em 17/12/2026; merge e deploy continuam gates separados. A Issue #103 (mandato de execução continuada) permanece aberta. PRs #31, #52, #53, #75, #78, #79–#81, #83 e #86 permanecem abertas nos estados registrados em TASKS.md.
- Pendente de decisão do fundador: reconciliar o gate de agendamento do Editorial Master §12 com o Workflow §7. Nenhum gasto, crédito, merge, deploy ou alteração de conta ocorreu nesta reconciliação documental.

## 2026-12-16 — Nome do recebedor Pix no texto da página Sobre (PR draft)

- Na seção de apoio de `src/pages/sobre/index.astro`, a linha do recebedor passa a exibir "Rodolfo Calado, fundador do 2ex-lab" em vez do nome completo, mantendo a instrução de conferir o nome no aplicativo do banco antes de confirmar.
- QR Code, código Pix (payload), chave e âncora `#apoie` inalterados: em conta de pessoa física, o nome completo do titular continua sendo exibido pelo banco na tela de confirmação do Pix, por regra do Banco Central.
- Preparado em PR draft para revisão do fundador: sem merge, deploy ou publicação nesta etapa.

## 2026-12-16 — Página Sobre alinhada à Identidade Textual v2.0 (PR draft)

- Atualizados somente os textos institucionais de `src/pages/sobre/index.astro`: introdução como laboratório independente de pesquisa e divulgação científica (site como biblioteca central, YouTube como distribuição audiovisual — D-031), pergunta orientadora e assinatura oficial "Conhecimento para compreender. Tecnologia para transformar."
- Seção "Sobre o editor" substituída por "Sobre o fundador": Rodolfo Calado como Gestor de Sistemas e UX Sênior, fundador e diretor estratégico, perspectiva Sistemas, UX e Neurodiversidade (D-029), com limites clínicos e privacidade familiar preservados; removida a apresentação anterior ("pai atípico e ex-gestor de sistemas").
- Frase de redes sociais futuras substituída pelo canal oficial no YouTube (https://www.youtube.com/@2exlab — "2ex-lab | Ciência, Sistemas e Neurodiversidade", novo episódio toda segunda às 19h com Short derivado — D-030).
- Preservados princípios editoriais, contato, seção de apoio com QR Code Pix oficial e âncora `#apoie`; sem alteração de artigos, menu ou identidade visual. Canais oficiais únicos: e-mail editorial e YouTube (@2exlab) — link do YouTube incluído também, de forma mínima, na navegação de contato do rodapé (`src/layouts/BaseLayout.astro`), sem nenhuma outra rede social.
- Preparado em PR draft para revisão do fundador: sem merge, deploy ou publicação nesta etapa.

## 2026-12-16 — D-031: arquitetura research-first e motor de pesquisa em quatro domínios (PR draft)

- Diretriz estratégica definitiva do fundador executada em branch isolada, para PR draft consolidada; merge, deploy e publicação não autorizados.
- `config/research-topics.json` versão 4: domínios A ciência/neurodiversidade (18 temas preservados), B UX/HCI, C sistemas, D acessibilidade/design universal, interseções explícitas e referenciais normativos/técnicos oficiais registrados separadamente da literatura.
- Novo `scripts/research_classification.py` (validação da configuração, classificação por domínio/interseção, classe de fonte); coletor com roteamento de provedores por tópico (PubMed/Europe PMC só em tópicos que tocam o domínio A), backfill de classificação em registros legados e falha isolada por provedor; deduplicação unindo domínios/interseções.
- Testes offline novos de classificação/configuração e dry-run do coletor com mocks; documentação reconciliada com documento canônico `docs/research-engine.md`.

## 2026-12-16 — D-030: Editorial Master do canal YouTube v1.0

- Criado `docs/youtube/EDITORIAL_MASTER.md` como diretriz estratégica e editorial canônica do canal (identidade de laboratório multidisciplinar, missão, público/promessa, três linhas permanentes = playlists existentes, padrão científico, personalidade editorial, pacote por episódio, governança e indicadores a cada 30 dias), aprovada com ajustes reconciliados por delegação expressa do fundador.
- Ajustes registrados na D-030: frequência vigente de 1 vídeo principal/semana (segundas, 19h) + 1 Short, com 2/semana como hipótese condicionada à avaliação de 30 dias e a estoque mínimo de 4 episódios aprovados; posicionamento do fundador conforme D-029; padrão audiovisual validado A1+B4 sobre fundo preto (paleta/imagem-mestra só como referência futura); apoio pela linha Pix na descrição (D-026); Short sempre com chamado ao site e ao vídeo longo; upload Privado no Studio + agendamento após aprovação do episódio; vidIQ só pesquisa/SEO/metadados/analytics; nenhum crédito sem autorização específica; investimento zero.
- Registrada a D-030 em DECISIONS.md, complementando D-008, D-012, D-024, D-025, D-026 e D-029; D-028 permanece reservada à PR #93, intacta. Referência cruzada em `docs/youtube/EDITORIAL_RULES.md` e `TASKS.md`, sem duplicação.
- Alteração somente documental, preparada em PR draft: sem merge, deploy, publicação, preview ou alteração de páginas públicas, artigos ou vídeos.

## 2026-12-15 — Reconciliação documental D-028: fluxo audiovisual verificado

- Auditoria técnica e documental das PRs #82/#93 constatou que o fluxo canonizado (NotebookLM → BiepBop → vidIQ como importador/publicador) não corresponde ao fluxo real aprovado e executado em 14–15/12/2026. Com aprovação do fundador, a D-028 foi reescrita como decisão vigente do fluxo verificado, com precedência sobre a D-021 e sobre as partes da D-025 que presumiam upload pelo vidIQ (histórico preservado com notas de substituição).
- Fluxo verificado registrado: pauta e pacote/dossiê com fontes verificadas (artigo opcional) → produção no padrão aprovado (vozes A1 quentes/lentas, espectro em camadas B4 reativo à narração, fundo preto, "2ex-lab" e título no topo, 2560×1440, legendas SRT separadas revisadas, pronúncia "two ex lab", áudio em torno de -14 LUFS, abaixo de 15 minutos) + 1 Short derivado por episódio → revisão humana integral → upload inicial Privado pelo YouTube Studio → publicação/agendamento somente com autorização explícita do fundador para a versão exata.
- Papéis corrigidos: vidIQ = pesquisa, SEO, títulos, metadados e analytics; upload/publicação pelo vidIQ é capacidade alegada e não comprovada, pendente de teste controlado futuro se o fundador quiser. NotebookLM/Gemini Notebook = apoio opcional de roteiro/pesquisa. BiepBop = experimental, não obrigatório nem validado. Identidade visual/presets aprovados não foram alterados.
- Estado verificado do canal: IA v2 pública (https://youtu.be/oiNVuz0Lrd8), Short da IA público, episódio Autismo e TDAH (https://youtu.be/ACTU9UJq788) e seu Short agendados para 17/12/2026 às 19h (UTC-3). Playlists públicas verificadas em 14/12/2026: Descobertas científicas (PLEEzynsBjVkg), Tecnologia que inclui (PLYcNs-mVkMqU) e O QUE É? — Glossário 2e & Neurodiversidade (PLAru4_QDo1j4, vazia, estreia prevista para jan/2027). Métricas de inscritos/visualizações sem fonte verificável foram removidas dos registros atuais. Verificação avançada do YouTube pendente, bloqueando comentário fixado, links clicáveis e vídeo relacionado do Short.
- PR #85 (D-026) integrado: linha de apoio Pix obrigatória nas descrições, já aplicada no episódio Autismo e TDAH agendado.
- PR #87 encerrado como obsoleto, substituído pela logo SVG transparente integrada no PR #88 e refinada no PR #89.
- PRs #90 e #92 integrados à main; deploy #114 executado em 15/12/2026 e verificado ao vivo (/llms.txt, /comece-por-aqui/ e página do tema TDAH). Sitemap reenviado ao Search Console em 15/12/2026, aguardando leitura do Google; conferência prevista para 22/12/2026.
- PR #93 permanece em draft, sem merge, aguardando revisão e aprovação do fundador desta reconciliação. PR #82 não deve ser integrada como está (conflito com a main e segunda "D-025"); o vídeo independente de artigo foi incorporado à D-028 e a duração do pacote “O Paradoxo da Dupla Excepcionalidade” aguarda decisão. PRs #83, #86 e #78 permanecem em estados separados para reconciliação/revisão.
- Nesta etapa documental nenhum vídeo foi enviado, publicado, agendado ou alterado.
- Atualização em 16/12/2026: PR #93 atualizada sobre a main vigente (com D-029 e D-030 já integradas), conflitos resolvidos preservando a D-028 e as decisões posteriores; permanece em draft, sem merge, aguardando decisão do fundador.


## 2026-12-16 — D-029: posicionamento profissional do fundador (Sistemas, UX e Neurodiversidade)

- Criado `docs/founder-professional-positioning.md` como documento canônico: fundador como Gestor de Sistemas e UX Sênior, perspectiva transversal em quatro dimensões, pergunta orientadora sobre variabilidade humana, protocolo das quatro categorias (evidência científica, análise profissional, experiência vivida, hipótese/proposta), limites clínicos preservados e referenciais técnicos verificados (ISO 9241-210:2019, WCAG 2.2/WAI, CAST UDL Guidelines 3.0, Princípios de Design Universal).
- Registrada a D-029 em DECISIONS.md, complementando D-008, D-012, D-024 e D-025 sem substituí-las; D-028 permanece reservada à PR #93. Referências cruzadas adicionadas aos documentos operacionais e editoriais, sem duplicação.
- Auditoria final de privacidade e consistência da PR: experiência vivida registrada apenas em termos genéricos, sem diagnósticos ou informações clínicas/pessoais de familiares; referenciais técnicos conferidos nas fontes oficiais, sem atribuição de certificação ao fundador.
- Alteração somente documental, preparada em PR draft para revisão do fundador: sem alteração visual/arquitetura do site, de artigos ou de vídeos.
- Revisão humana concluída e merge da PR #96 autorizado pelo fundador em 2026-12-16; deploy e publicação continuam sem autorização.

## 2026-12-16 — Menu mobile em uma linha rolável

- Navegação principal no mobile (≤700px) passa a uma única linha com rolagem horizontal por toque, sem quebra em duas linhas: os 7 itens não cabem em ~360px mesmo com o rótulo "Início" (print do fundador em 16/12/2026).
- Fade na borda direita indica continuação; alvos de toque de 44px; itens, URLs, botão Acessibilidade, logo e desktop inalterados. Mudança só de CSS em `src/layouts/BaseLayout.astro`.
- Preparado em PR draft para revisão do fundador: sem merge e sem deploy nesta etapa.

## 2026-12-16 — Rótulo do menu: "Início"

- Item de navegação principal renomeado de "Comece por aqui" para "Início" (o rótulo longo quebrava o menu mobile em duas linhas, conforme print do fundador em 16/12/2026).
- URL `/comece-por-aqui/`, título e conteúdo da página inalterados; demais itens do menu inalterados.
- Preparado em PR draft para revisão do fundador: sem merge e sem deploy nesta etapa.

## 2026-12-15 — GEO e linguagem simples

- Adicionado `public/llms.txt` com resumo do projeto e links de entrada para leitores e sistemas de IA.
- Nova página `/comece-por-aqui/` em linguagem simples para quem está chegando ao tema da dupla excepcionalidade, com três perguntas frequentes e links para os textos completos.
- Link "Comece por aqui" na navegação principal e rota incluída no sitemap.
- Sem analytics novo e sem alteração nos artigos; o bloco de apoio Pix ao fim dos artigos já existia e foi mantido.
- Merge aprovado pelo fundador em 15/12/2026 (PR #92); deploy #114 executado no mesmo dia e verificado ao vivo (/llms.txt e /comece-por-aqui/ no ar).
## 2026-12-15 — PR draft: temas secundários e bloco de vídeo nos artigos

- Adicionado campo opcional `secondaryCategories` ao schema dos artigos; contagem e filtro das páginas de temas passam a incluir categorias secundárias, sem mudar a categoria principal de nenhum texto.
- TDAH, Tecnologias assistivas/IA e Altas habilidades preenchidos com textos já publicados (temas vazios de 11 para 8); os 8 temas restantes seguem visíveis "em expansão editorial" nesta mudança.
- Bloco "Assista à conversa" adicionado aos artigos de coexistência autismo/TDAH e IA na educação de estudantes 2e, ligando aos episódios do canal.
- Preparado em branch e PR draft para revisão do fundador. Atualização de 15/12/2026: PR #90 integrado à main, deploy #114 executado e página do tema TDAH verificada ao vivo listando o artigo de autismo/TDAH.

## 2026-12-14 — D-025: manual exclusivo do YouTube, audiocast e upload via vidIQ

- Criada a pasta docs/youtube/ com README, regras editoriais/visuais, fluxo operacional, modelo de pacote por episódio e modelo de registro por vídeo.
- Definido audiocast minimalista como formato padrão, usando os vídeos recentes avaliados pelo fundador como referência e mantendo narração como protagonista.
- Fluxo registrado à época (histórico): após aprovação humana do vídeo, vidIQ prepararia metadados e executaria o upload ao YouTube em modo Privado; publicação/agendamento exige autorização explícita posterior.
- À época, a D-025 prevaleceu sobre instruções antigas conflitantes de upload manual pelo YouTube Studio e sobre a direção visual genérica anterior.
- Documentação aprovada para integração; nenhuma publicação pública ou alteração do site foi realizada.
- Nota de atualização (15/12/2026): as partes da D-025 que presumiam upload pelo vidIQ foram revogadas pela D-028; permanecem o audiocast minimalista e o limite abaixo de 15 minutos. O procedimento verificado de upload/agendamento é o YouTube Studio.

## 2026-12-14 — Proposta documental D-024: terceira esteira audiovisual de tecnologia e acessibilidade

- Registrada em branch isolada a diretriz para uma terceira esteira complementar: descobertas e reviews críticos de produtos/serviços de IA, acessibilidade, design universal, UX inclusiva e tecnologias assistivas.
- Incluídos critérios de avaliação verificável, distinção entre teste prático e análise documental, privacidade/LGPD, acessibilidade, custo total, alternativas, limites clínicos e transparência comercial.
- Reforçados independência editorial, disclosure de afiliados, proibição de reviews pagos positivos e investimento financeiro zero.
- Alteração documental aprovada pelo fundador e integrada à documentação operacional; não houve produção, compra, parceria, publicação ou alteração no site.

## 2026-12-11 — PR #76 integrado: distribuição, privacidade e participação (D-023)

- PR #76 integrado à `main` por squash no commit `190480c7d283ff29f4d4e63933948612d9a403d2`.
- O build da `main` concluiu com sucesso na execução [#48840990398](https://github.com/2exlab/2exlab.github.io/actions/runs/48840990398).
- As rotas `/recursos/`, `/participar/` e `/privacidade/`, os ajustes de navegação/sitemap e os recursos de participação e compartilhamento estão agora no código da branch principal.
- Nenhum deploy foi executado nesta etapa (11/12/2026); o deploy posterior da main foi executado no workflow #114 em 15/12/2026 e verificado ao vivo. A publicação em GitHub Pages continua manual e requer autorização específica; a revisão interativa em dispositivo móvel, teclado e contraste permanece pendente.
- A auditoria anexada de 03/12 foi confrontada com o histórico atual: correções A–C já haviam sido integradas pelo PR #42; PubMed/Europe PMC e o gerador compartilhado de pacotes já estavam implementados. D-014 permanece inalterada.

## 2026-12-11 — Distribuição, monetização ética e participação de leitores (D-023)

- Criada biblioteca /recursos/ com três conjuntos de recursos de acessibilidade documentados oficialmente (Android Reading mode, Windows 11 e iPhone), sem comissão, e área dinâmica para recomendações ligadas a artigos publicados; estado vazio transparente para recomendações comerciais/editoriais ainda não existentes.
- Avaliações iniciais, requisitos, limites, privacidade e fontes oficiais registrados em docs/resource-evaluation.md. Não foram declarados testes práticos nem eficácia clínica.
- Criadas as páginas /participar/ (sugestões por e-mail e RSS) e /privacidade/ (descrição factual dos recursos de dados atuais). Não foram adicionados comentários, formulários públicos, cadastro ou upload.
- Artigos recebem canal de comentário editorial por e-mail, compartilhamento Bluesky e cópia do link; homepage, navegação e sitemap apontam para os novos recursos.
- Schema de recomendações ampliado com campos opcionais de público, acessibilidade, privacidade, custos, limitações e evidência.
- Atualizadas políticas de monetização e conteúdo Evergreen; documentados baseline de distribuição e rotina mensal em docs/distribution-measurement.md.
- Triagem de afiliados documentada em docs/affiliate-programs-research.md: Awin é candidato posterior; Amazon deve aguardar audiência por exigir três vendas qualificadas em 180 dias; Hotmart exige diligência produto a produto. Nenhuma conta foi criada.
- Registrada D-023: manter GA4 em draft e não instalar rastreamento sem revisão específica; priorizar Search Console, RSS, YouTube Studio e GitHub Traffic.
- Baseline consultado em 11/12/2026: Search Console retornou 0 cliques/impressões em 28 dias e “URL is unknown to Google” nas URLs prioritárias; canal @2exlab ainda sem vídeos públicos naquela data. Isso não prova ausência absoluta de visitantes. Fotografia histórica, superada em 14–15/12/2026 (ver entrada de reconciliação D-028).
- CI do PR validado na execução #633 (commit 63125cad): testes offline, Astro/TypeScript, build e verificação de páginas/links internos concluídos com sucesso.
- Revisão humana final, conferência visual móvel, verificação/submissão do sitemap no Search Console e rechecagem da indexação continuam pendentes. Nenhuma integração à main, publicação ou deploy nesta etapa.

## 2026-12-11 — Deploy público dos seis artigos
- Workflow manual `Deploy 2ex-lab to GitHub Pages` executado no commit `931a12e3753b4284c8cf1009dad0a525f7fe5ba9`; execução [#48810812433](https://github.com/2exlab/2exlab.github.io/actions/runs/48810812433) concluída com sucesso.
- Jobs `build` e `deploy` concluídos; validação de páginas/links internos e submissão do sitemap ao IndexNow concluídas.
- A disponibilidade HTTP das seis rotas e do sitemap não pôde ser confirmada externamente nesta sessão por falha de resolução DNS no ambiente. Atualização: deploys posteriores foram executados e o deploy #114 (15/12/2026) foi verificado ao vivo; sem afirmação de verificação individual das seis rotas de 11/12.
- Próxima etapa da esteira: executar nova descoberta a partir da `main`; o disparo manual requer a interface do GitHub Actions, pois o conector não expõe `workflow_dispatch`.

## 2026-12-11 — Publicação autorizada de artigos científicos
- Revisão humana e aprovação expressa do fundador registradas para os seis artigos preparados nesta rodada; revisor e data identificados nos metadados de cada artigo.
- PR #68 integrou quatro artigos (IA × 2e; coexistência autismo/TDAH; escala brasileira AH/SD + TDAH; processamento sensorial AH/SD + TDAH) pelo squash commit c7ce6c4dab9a067bdfce704921556158f59e784b.
- PR #71 integrou o artigo sobre perfis de leitura e escrita em adolescentes com altas habilidades e dislexia pelo squash commit 4d79d3f1fb0a5fad7ee4885389019023e15c09a6.
- Esta atualização integra o artigo sobre experiências escolares de adultos autistas com altas habilidades, DOI 10.3390/educsci16081254, com dossiê e pacote editorial.
- Os artigos mantêm limites metodológicos e de generalização; nenhum conteúdo protegido de terceiros foi reproduzido.
- Os builds dos PRs #68, #71 e #72 passaram. O build pós-merge da main no commit 30c7d7ee53c8a34f3ac99e32362b57be66cf61ca passou na execução [#48810060450](https://github.com/2exlab/2exlab.github.io/actions/runs/48810060450). O deploy manual foi executado em seguida (ver entrada “Deploy público dos seis artigos”) e novamente no workflow #114 em 15/12/2026.
 
## 2026-12-11 — Publicação de artigo sobre leitura e escrita na 2e com dislexia
- Revisão humana e aprovação expressa do fundador concluídas em 2026-12-11; artigo publicado com revisor humano identificado.
- Integrados o artigo autoral, o dossiê científico e o pacote editorial de Alonso Benito, Pérez Sánchez & Bueno Villaverde (2026), DOI `10.3390/jintelligence14060108`.
- Preservados os limites: amostra retrospectiva de 111 estudantes em centro espanhol, contexto linguístico específico, ausência de correção para comparações múltiplas e possível sobreposição não esclarecida com estudo correlato.
- CI do PR de origem #69 aprovado após atualização editorial; nova validação da branch consolidada obrigatória.
 
## 2026-12-11 — Revisão de interpretação estatística do estudo sensorial
- Corrigida a síntese do estudo Johnson-Constantin et al. (2026), DOI `10.1177/00169862261448142`: os coeficientes dos modelos são apresentados em escala logarítmica e os autores alertam que valores numéricos modestos podem representar diferenças proporcionais relevantes.
- Removida a classificação genérica dos efeitos como "pequenos", que não era sustentada diretamente pela interpretação dos autores.
- Atualizados artigo, dossiê e pacote editorial. Build #594 do HEAD final aprovado: https://github.com/2exlab/2exlab.github.io/actions/runs/48807499134.
 
## 2026-12-11 — CI final do PR #68
- Build #589 do HEAD `807755affc76e37f59c56efcac59ef38d58e72e5` aprovado: validação da automação científica, testes offline editoriais/científicos, diagnóstico Astro/TypeScript, build Astro e verificação de páginas/links internos. [Execução #589](https://github.com/2exlab/2exlab.github.io/actions/runs/48806851841).
- PR #68 integrado à main pelo squash commit c7ce6c4dab9a067bdfce704921556158f59e784b; os quatro artigos foram aprovados pelo fundador, marcados como published e integrados após CI verde.

## 2026-12-11 — Complemento de evidência conceitual na pauta de IA × 2e
- Na revisão científica do PR #68, identificada e lida a contribuição teórica Ronksley-Pavia & Munro (2026), DOI `10.3390/educsci16070990`, publicada em 23/06/2026, antes da busca ERIC (20/08/2026) da revisão de Alsamiri. O artigo não aparece na bibliografia da revisão de escopo.
- O texto teórico propõe cinco dimensões de possível alinhamento funcional entre GenAI e perfis de altas habilidades/2e, mas explicita que o quadro é exploratório e requer validação empírica; não contém ensaio com estudantes nem resultados de aprendizagem medidos.
- Atualizado o artigo de IA, pacote editorial e novo dossiê contextual. A contagem de dois estudos elegíveis da revisão Alsamiri permanece, mas agora é contextualizada como resultado da estratégia de busca/critério, não inventário absoluto da produção conceitual.
- Nenhum conteúdo protegido de terceiros foi copiado; artigo permanece `in-review`. Build do HEAD atualizado pendente.
 
## 2026-12-11 — Atualização de GitHub Actions
- PR #37 integrado: `actions/deploy-pages` v4 → v5, merge commit `d8ce1048f74c293804eda47b310d23f803b3fb69` (branch main inclui esta atualização).
- PR #38 integrado: `peter-evans/create-pull-request` v7 → v8, merge commit `e755db4c61189151f24678823f8d52cd1db0f13c`.
- Build pós-merge da `main` #568 aprovado: https://github.com/2exlab/2exlab.github.io/actions/runs/48804086272.
- A execução real de discovery ainda é necessária para validar o fluxo de criação de PR com a Action v8; a Action de deploy não foi executada porque nenhum deploy foi autorizado.
 
## 2026-12-11 — Novas pautas científicas e drafts editoriais
- Identificada a revisão sistemática Radhakrishnan et al. (2026), DOI `10.3390/educsci16060941`, mas confirmado que o artigo correspondente já existe e está publicado em `src/content/pesquisas/intervencoes-estudantes-autistas-altas-habilidades-2e.md`; nenhuma duplicata criada.
- Avaliada a revisão de escopo Alsamiri (2026), DOI `10.3389/fpsyg.2026.1927003`: 65 registros, cinco textos completos e dois estudos elegíveis; apenas um envolveu estudantes reais. Limitações: ERIC como base principal, triagem por um revisor, idioma inglês, protocolo não registrado publicamente e sem busca dedicada de literatura cinzenta.
- Avaliada a revisão narrativa estruturada Adamou (2026), DOI `10.3390/brainsci16121345`, e o estudo primário EPINED de Canals et al. (2024), DOI `10.1002/aur.3146`. O conteúdo diferencia triagem, diagnóstico confirmado e registro administrativo; não extrapola a estimativa espanhola para o Brasil.
- Preparados quatro artigos autorais, cinco dossiês científicos/contextuais e quatro pacotes editoriais. Após revisão humana e autorização expressa do fundador em 2026-12-11, os quatro artigos foram publicados e integrados pelo PR #68 (squash c7ce6c4dab9a067bdfce704921556158f59e784b). Nenhum abstract, texto integral, item de escala ou figura de terceiros foi copiado.
- Incluído estudo brasileiro de Ogeda & Omote (2026), DOI `10.1590/1980-54702026v32e0084`: 271 professores de 24 escolas da região de Marília/SP; escala reduzida de 39 para 32 itens; CFI/TLI melhoram, mas RMSEA/SRMR permanecem ligeiramente acima de 0,08; autores recomendam novas validações e normatização. Não tratar os percentuais da amostra como prevalência nem a escala como diagnóstico.
- D-022 registra autorização operacional condicional para o agente preparar e publicar artigos que cumpram os critérios, sem revogar D-002: revisão humana e aprovação individual continuam obrigatórias.
- A revisão humana individual foi concluída e a aprovação editorial do fundador registrada em 2026-12-11; os quatro artigos têm humanReviewedBy e humanReviewedAt preenchidos. O deploy de produção segue dependente do workflow manual.
- Incluído estudo original de Johnson-Constantin et al. (2026), DOI `10.1177/00169862261448142`: 209 crianças em quatro grupos; interação entre altas habilidades e TDAH observada em registro sensorial. Os coeficientes estão em escala logarítmica e não devem ser classificados como pequenos apenas pela magnitude numérica. Medidas parentais, amostra canadense e exclusão de TEA limitam generalização; não extrapolar para 2e autista.
- A revisão sistemática sobre intervenções para estudantes autistas com altas habilidades já estava coberta por artigo publicado em 28/11, portanto foi descartada como pauta duplicada.
- Próxima etapa: concluir a integração dos dois artigos restantes após CI verde; manter a descoberta automática pendente até executar o workflow corrigido a partir da main.

## 2026-12-11 — Higiene operacional, dependências e reconciliação da descoberta
- PR #39 integrado à `main` por squash commit `e8ab8053344adae66267b30c3dedea4aa3f61ca3`: atualização de `actions/checkout` v4 → v7 em seis workflows. CI do PR aprovado em [#48360627591](https://github.com/2exlab/2exlab.github.io/actions/runs/48360627591); validação da `main` após o merge concluída com sucesso no build [#563](https://github.com/2exlab/2exlab.github.io/actions/runs/48802002423).
- PR #52 convertido em draft: contém inbox de descoberta de 07/12 anterior às correções do PR #65, com 11.476 linhas adicionadas; não integrar nem usar como base de dados atual. A branch permanece porque PR #53 depende dela.
- PR #63 continua draft e pausado; descrição operacional foi simplificada para refletir D-021 (upload Privado) e proibir qualquer atividade com o MP4 até nova solicitação.
- Confirmado que `SECURITY.md` e `.github/dependabot.yml` existem na `main`; `package-lock.json` não existe. Tentativa de clone para gerar lockfile falhou por erro de resolução DNS de `github.com`; nenhuma dependência foi instalada nem alterada localmente.
- Nenhum deploy, publicação científica, upload audiovisual ou alteração de conteúdo público foi realizado.
- Próximo passo: executar manualmente o workflow de descoberta corrigido a partir da `main`, revisar o novo inbox e então reconciliar o dossiê/pacote autoral do PR #53 sem carregar inbox histórico.

## 2026-12-09 — Integridade dos metadados científicos corrigida (PR #65)
- Inspeção do inbox de descoberta de 2026-12-07 encontrou uma publicação futura e 19 valores PMCID não canônicos.
- PR #65 integrado à `main` pelo squash commit `7f7903e2971247f34cb4dab1ad289e8ed0fc5449`.
- Filtro de datas futuras aplicado a registros existentes, OpenAlex, PubMed, Europe PMC e Crossref; o inbox registra a quantidade descartada.
- PMCID normalizado para o padrão canônico `PMC[0-9]+`; identificadores NIHMS isolados não são tratados como PMCID.
- Testes offline de regressão e build do PR aprovados. Build pós-merge da `main` #554 em validação no momento do registro.
- Nenhum inbox foi sobrescrito, nenhum conteúdo editorial foi publicado e nenhum deploy manual foi solicitado.
- Próximo passo: executar manualmente a descoberta real e revisar o relatório antes de aceitar o novo inbox.

## 2026-12-09 — Remoção de capacidade residual de preview concluída (PR #66)
- Removida de `src/pages/pesquisas/[...slug].astro` a condição `BASE_URL.startsWith('/pr-preview/')`; somente artigos com `editorialStatus: published` geram rotas públicas.
- PR #66 integrado pelo squash commit `3bda36f52a78abf8aae35917786ad54a1e2634da`; build #557 e build pós-merge #558 aprovados.
- Nenhum conteúdo publicado foi alterado; nenhum preview público ou deploy manual foi criado.
- PRs #23 e #24 encerrados como supersedidos por recursos já presentes na `main`; PR #31 convertido em draft para aguardar avaliação de privacidade/consentimento.
- PR #53 permanece draft; não incorporar seu inbox histórico de 230 registros. PR #63 permanece draft e a avaliação do MP4/Short 001 está adiada por solicitação do fundador.

## 2026-12-04 — Pacote audiovisual do estudo Lesecq e integração oficial com Gemini Notebook
- PR #55 integrado (`d7655b6`): pacote interno de pré-produção para o artigo já publicado sobre Lesecq et al. (2026), com roteiro falado, dossiê autoral, storyboard, direção visual D-013, SEO/GEO, descrição, tags, thumbnail e checklist de acessibilidade.
- PR #56 integrado (`d82f4ea`): gerador de pacotes passou a incluir estruturas próprias de YouTube (SEO/GEO, thumbnail, NotebookLM, direção visual e acessibilidade).
- PR #58 integrado (`5d2e2b6`): o gerador preserva conflitos bibliográficos; CI passou a executar toda a suíte offline. O teste de integração chama o ponto de entrada real do gerador com os metadados selecionados de Lesecq e confirma proveniência, links, licença não verificada, datas conflitantes e ausência de conteúdo protegido.
- PR #60 integrado (`264cd01`): sincronizador local para a API oficial Gemini Notebook, em Public Preview. Envia somente o pacote autoral e o artigo autoral do 2ex-lab; não ingere páginas Wiley/PubMed/PMC como fontes, preservando D-014.
- Validação no PR #60: 39 testes offline aprovados; `py_compile`, Astro/TypeScript, build e validação de páginas/links internos aprovados em [execução #47259879103](https://github.com/2exlab/2exlab.github.io/actions/runs/47259879103).
- A API Gemini Notebook é gratuita durante a Public Preview, mas exige conta Google pessoal, projeto Cloud e OAuth. A API ainda não gera Video Overview; essa etapa continua na interface.
- Estado: pacote de pré-produção pronto e integração de ingestão implementada; a primeira autenticação e sincronização no notebook pessoal ainda dependem do responsável. Nenhum vídeo foi gerado, publicado ou agendado. Sem custos, sem Vercel, sem tokens no GitHub Actions.
- PRs #57 e #59 foram encerrados como duplicados dos PRs consolidados #58 e #60.

## 2026-12-04 — Fases C/D: dossiês enriquecidos e pacote editorial integrado
- Integradas pelo PR #50 (squash commit `c3af424c35a8e73e2eaf50d7628b0f61a7f2a08f`) sobre a `main`, após aprovação dos testes científicos e do build do site.
- Dossiês agora apresentam identificadores DOI/PMID/PMCID/OpenAlex, bases de origem, proveniência, estado de acesso/licença e conflitos bibliográficos; campos de leitura, métodos, resultados e limitações continuam reservados à consulta da publicação original.
- Criado gerador de pacote Markdown único por pauta, reutilizável por artigo e vídeo, com seleção editorial explícita, matriz de afirmações rastreáveis e portões separados de revisão humana.
- O workflow manual cria PR interno; preserva dossiês/pacotes já editados e não altera a coleção pública Astro, não publica e não agenda.
- D-014 preservada: somente metadados, links e licenças verificadas; nenhum abstract/resumo ou texto integral de terceiros é copiado. Sem custo ou dependências novas.
- CI científico: 7 novos testes editoriais mais a suíte existente aprovados em [execução #47247586280](https://github.com/2exlab/2exlab.github.io/actions/runs/47247586280); build aprovado em [execução #47247586516](https://github.com/2exlab/2exlab.github.io/actions/runs/47247586516).
- A validação operacional de uma pauta real permanece pendente porque `data/discovery/inbox.json` ainda não existe na `main`; requer executar a descoberta, selecionar fontes e conferir o pacote com revisão humana.

## 2026-12-04 — Fase A integrada à main
- Integrada pelo PR #46 no commit `f72308e5e25d838e2abb2ece9fadeeee060577d0`, diretamente sobre a `main` e sem duplicar a arquitetura/D-014.
- CI de contrato científico aprovado (14 testes em Python 3.12) e build do site aprovado no PR #46.
- Normalização, deduplicação conservadora, remoção preventiva de conteúdo protegido e preservação de decisões editoriais passam a fazer parte da base principal.

## 2026-12-04 — Fase B: adaptadores PubMed e Europe PMC validados e ativados
- Implementados adaptadores PubMed (ESearch + ESummary, sem EFetch) e Europe PMC REST em `resultType=lite` (nunca `core`), sem dependências externas.
- Integração com OpenAlex/Crossref e deduplicação da Fase A; timeout, retry/backoff, cache em memória por URL, lotes limitados, throttling conservador e avisos independentes.
- Testes offline cobrem respostas simuladas, resultados vazios, falhas, payloads inválidos, cache, retry HTTP, datas e reconciliação de identificadores.
- Integrado à `main` pelo PR #49 (merge commit `abb0e6b3ad85816961fef1a4b6a9ac767faa2b19`); 27 testes offline e build do site aprovados.
- Smoke test real aprovado em [execução #47245540324](https://github.com/2exlab/2exlab.github.io/actions/runs/47245540324): 2 registros PubMed + 2 Europe PMC; 4 após deduplicação; nenhum abstract/texto integral, nenhuma licença não verificada e zero registros persistidos.
- Após a validação real, `additional_providers_enabled` foi alterado para `true`. A descoberta agendada passa a consultar os dois provedores, sob limites conservadores e com falha isolada.
- Nenhuma publicação, dependência, chave, cobrança ou alteração de conteúdo Astro.

## 2026-12-04 — Fase B: registro intermediário da implementação (etapa histórica, superada pela validação e ativação acima)
- Criado módulo `scripts/research_adapters.py` com consultas PubMed via ESearch/ESummary e Europe PMC via REST `resultType=lite`; nenhum EFetch ou resposta `core` é utilizado.
- Mapeamento limitado a metadados bibliográficos, identificadores, links, proveniência e indicador OA; licença não é inferida e nenhum abstract/texto integral é encaminhado.
- Integrados os adaptadores ao fluxo existente OpenAlex/Crossref com deduplicação pelo contrato da Fase A, avisos por provedor e proteção do inbox quando todos os provedores de descoberta falham.
- Adicionados testes simulados para respostas, ausência de resultados, falhas de provedor, cache e reconciliação PubMed/Europe PMC. CI e consulta real controlada ainda pendentes.
- Implementação em branch `feat/pubmed-europepmc-adapters`; sem publicação, dependências, segredos ou custos novos.

## 2026-12-04 — Fase A da integração científica implementada em branch isolada
- Criado `scripts/research_records.py`: normalização de DOI/PMID/PMCID/OpenAlex ID, proveniência, fontes, estado de acesso/licença e deduplicação conservadora.
- A normalização remove campos de abstracts/resumos e texto integral recursivamente; flags de acesso aberto não inferem licença.
- Deduplicação usa identificadores como chaves prioritárias; fallback por título/ano exige sobreposição de autores e não pode contradizer identificadores existentes.
- Estado editorial humano, notas e proveniência são preservados; conflitos bibliográficos são registrados em vez de sobrescritos silenciosamente.
- Suíte ampliada para 14 testes offline e workflow CI dedicado, sem dependências externas ou consultas a APIs.
- CI aprovado: 14 testes em Python 3.12 na execução [#47243598657](https://github.com/2exlab/2exlab.github.io/actions/runs/47243598657), commit de código `d132c36`. Ainda não conectado aos adaptadores existentes nem publicado.

## 2026-12-03 — Aprovação da política conservadora de conteúdo científico (D-014)
- O fundador aprovou armazenar apenas metadados bibliográficos, identificadores, links e informações de acesso/licença quando verificadas.
- Fica vedado copiar, armazenar ou republicar abstracts/resumos de terceiros e textos integrais; acesso aberto/gratuito não equivale a licença de reprodução.
- Sínteses originais do 2ex-lab continuam permitidas após leitura e verificação humana, com atribuição e links rastreáveis.
- A decisão foi registrada em `DECISIONS.md`; o plano D-011 e as tarefas P0 foram atualizados no PR #44.
- Próxima etapa técnica: Fase A em branch isolada, com testes offline de contrato, normalização e deduplicação; sem publicação ou alteração direta da produção.

## 2026-12-03 — Proposta técnica para evolução da esteira científica (D-011)
- Preparada proposta documental em `docs/scientific-dossier-pipeline-plan.md`, baseada na inspeção dos adaptadores OpenAlex/Crossref, do workflow de descoberta e do gerador atual de dossiês.
- Define fases para normalização/proveniência, integração complementar de PubMed e Europe PMC, deduplicação, dossiê enriquecido e pacote editorial único por pauta/episódio.
- Registra a divergência sobre abstracts/textos integrais e recomenda, provisoriamente, metadados, links e licenças verificadas sem copiar conteúdo até decisão explícita do fundador.
- PR #44 aberto para revisão. Proposta não altera código, workflows, conteúdo público ou política editorial; implementação permanece pendente.

## 2026-12-03 — Auditoria da automação científica e correções A–C (D-011)
- Consolidado o estado da esteira existente: descoberta primária via OpenAlex, enriquecimento/corroboração via Crossref, seleção editorial e geração de dossiês; não foram duplicados componentes.
- Correções A–C integradas pelo PR #42 (merge commit `23672f525b5b8891b07a68bf8d9fe57ca753e669`): isolamento de falhas OpenAlex por tópico, correção do User-Agent para o repositório oficial e seleção opcional de estudos por DOI no workflow manual.
- O build da main (#310) e o deploy do GitHub Pages (#90) associados ao commit de integração concluíram com sucesso. Isso valida o pipeline de build/deploy, não uma execução real de descoberta com APIs externas.
- A auditoria de 03/12 foi baseada no snapshot do repositório e em testes locais simulados/estáticos; não incluiu instalação de dependências, build local nem consulta real às APIs. A cobertura PubMed/Europe PMC e o pacote único por episódio permanecem pendentes; a política sobre inclusão de abstracts/textos integrais requer decisão do fundador.
- Nenhum conteúdo científico foi publicado. Achados adicionais da auditoria permanecem fora do escopo e não foram alterados.

## 2026-12-03 — Pacote de produção NotebookLM do Episódio 01
- Criado docs/notebooklm-ep01-source-pack.md com quatro revisões científicas, limites de evidência, síntese, roteiro falado inicial, direção de arte e prompt de Video Overview.
- Os percentuais 60% e 7% foram enquadrados como proporções de estudos na revisão de Maki et al. (2026), não como prevalência de pessoas 2e.
- O pacote é material de preparação; a importação no NotebookLM, geração, revisão humana e aprovação de publicação permanecem pendentes.
- Nenhum vídeo foi gerado ou publicado nesta etapa.

## 2026-12-03 — Direção de arte e continuidade do Episódio 01 (D-013)
- Registrada a imagem-mestra enviada pelo fundador como referência de continuidade visual para audiovisual do 2ex-lab.
- Formalizado baseline: azul-marinho profundo, azul-petróleo e âmbar; estética editorial científica minimalista e sofisticada; tipografia legível, composição arejada e infográficos verificáveis.
- Acrescentadas regras para manter consistência de contornos, formas, textura, proporções, tom e acessibilidade entre cenas.
- Criado pacote de produção do Episódio 01 com o estado conhecido da versão de trabalho e a correção pendente de B-roll no trecho aproximado 01:01–01:13.
- Não foram alterados arquivos públicos do site, não foi feita publicação e não foi agendado conteúdo.

## 2026-12-03 — Requisito inegociável: esteira científica → NotebookLM (D-011)
- O fundador reafirmou o fluxo previamente acordado: descoberta em Crossref/OpenAlex/PubMed/Europe PMC, seleção/deduplicação, dossiê científico, roteiro/prompt/fontes/direção visual e pacote de link único para NotebookLM.
- A prioridade é implementar primeiro a esteira compartilhada de descoberta científica e geração de dossiês, reutilizável em artigos e vídeos.
- A inclusão direta no NotebookLM só poderá usar API oficial, gratuita e autorizada; até lá, um único pacote/link para importação manual é o limite operacional aceitável para a conta pessoal.
- Requisito de menor fricção para o fundador; sem serviços pagos, integrações não oficiais ou publicação automática. Revisão humana e autorização de publicação permanecem obrigatórias.

## 2026-12-03 — Diretriz editorial audiovisual (D-010)
- Registrada a produção audiovisual como frente editorial própria, integrada ao posicionamento D-008.
- Criado `docs/audiovisual-editorial.md` com critérios de pauta, pesquisa, narrativa, linguagem visual, acessibilidade, ferramentas, custo zero, revisão humana e distribuição.
- Alinhados MASTER_PROMPT, AGENTS, PROJECT_CONTEXT, DECISIONS, TASKS e o fluxo editorial multiplataforma.
- Formato e duração deixam de ser presumidos: NotebookLM/Video Overview é opção auxiliar, não padrão obrigatório.
- Primeiro ciclo valida um episódio principal antes de ampliar para Shorts, podcast/Spotify ou outras plataformas. Nenhuma publicação sem autorização explícita.
- Alterações documentais propostas em branch isolada; integração depende de revisão e validação.

# CHANGELOG — Operação do projeto

## 2026-12-03 — Baseline de segurança do repositório (D-009)
- Preparada branch `security/github-native-baseline-2026-12-03` a partir de `main`.
- Adicionado `SECURITY.md` com canal privado de relato pelo contato institucional.
- Configurado Dependabot semanal para GitHub Actions, com limite de três PRs abertos.
- Dependabot npm, `npm audit` e `npm ci` permanecem adiados: não há `package-lock.json` genuíno validado.
- Nenhuma configuração da conta GitHub foi alterada pelo agente; o estado dos recursos globais e específicos do repositório ainda precisa de confirmação.
- Nenhuma alteração no site, conteúdo editorial, hospedagem ou serviço externo foi realizada.
- PR #36: build do workflow #294 concluído com sucesso; integração registrada após validação final.

## 2026-12-03 — Posicionamento editorial ampliado (D-008)
- O fundador aprovou ampliar o posicionamento para a interseção entre ciência, tecnologia, saúde, acessibilidade e experiência humana, mantendo 2e e neurodivergências como foco.
- Ciência permanece como fundamento metodológico; tecnologia, UX e acessibilidade passam a ser frentes editoriais e de investigação.
- Limites clínicos explícitos: sem diagnóstico, avaliação clínica individual, prescrição ou tratamento; não declarar eficácia clínica sem evidência apropriada.
- Implementação documental no PR #34, branch `docs/editorial-positioning-2026-12-03`, integrada à `main` em 2026-12-03 pelo squash commit `896ebdcc800c0245274510f23d5e6104d01c04f3`.
- Build do PR #34 (workflow #291) e build/deploy da `main` (workflows #292 e #86) concluíram com sucesso.
- Nenhuma alteração de código do site, artigo, categoria, página pública ou conteúdo editorial foi incluída nessa integração.

## 2026-12-02 — Privacidade do contato institucional
- Removido o endereço de e-mail pessoal da página Sobre; o único contato público exibido é 2exlab.br@gmail.com.
- Alteração isolada em `src/pages/sobre/index.astro`; apresentação editorial, Pix e demais conteúdos preservados.
- Implementação em branch `fix/email-contato-publico`; verificar o estado atual antes de qualquer nova alteração.

## 2026-12-02 — Sistema operacional de agentes integrado
- Criados MASTER_PROMPT.md e AGENTS.md.
- Criados PROJECT_CONTEXT.md, DECISIONS.md, TASKS.md e CHANGELOG.md.
- PR #29 integrado à main no commit `7362dd52c0504e9ba46dfa13ae2b4f7f65dacd29`.
- Build e deploy de GitHub Pages no push da main concluíram com sucesso.

## 2026-12-02 — Auditoria UX, acessibilidade e integridade editorial
- Inspecionados layout compartilhado, páginas editoriais, navegação, SEO técnico e workflows.
- Calculados contrastes das paletas claro, preto e sépia; todos os pares de texto excedem WCAG AA.
- Conferidos o payload Pix copiado e o CRC16 (checksum `1A9E`).
- Conferidos títulos, DOIs e tipos editoriais das fontes centrais dos dez artigos publicados e referências adicionais; resultados e limites registrados em `docs/ux-audit-2026-12-02.md`.
- Confirmada a presença dos metadados de revisão humana nos dez artigos; isso não substitui revisão crítica do texto integral.
- Build e validador automatizado do site no PR #30 concluíram com sucesso.
- Removido `.github/workflows/preview.yml`, que apenas gerava artefatos de preview de PR; o workflow `build.yml` permanece executando testes e build.
- Nenhuma alteração de CSS, conteúdo publicado ou configuração de produção foi feita nesta auditoria.

## 2026-12-03 — Diretriz permanente ciência ↔ tecnologia e perspectiva profissional (D-012)

- O fundador definiu como inegociável estabelecer paralelos entre ciência e tecnologia em todo o 2ex-lab quando pertinentes, com foco em acessibilidade, UX, tecnologias assistivas, ferramentas digitais e IA como suporte.
- Recomendações devem ser contextuais, discretas e não invasivas; explicitar evidências, limites, riscos, privacidade, custo e alternativas não digitais.
- A experiência profissional do fundador em UX, gestão de sistemas e tecnologia poderá aparecer como perspectiva aplicada, claramente distinta de evidência científica e autoridade clínica.
- Registrada em MASTER_PROMPT, AGENTS, PROJECT_CONTEXT, DECISIONS, TASKS e fluxo editorial. Nenhuma publicação ou alteração pública foi autorizada por esta decisão.

## 2026-12-04 — Fase A da esteira científica implementada e validada

- Implementado `scripts/research_records.py`: normalização de DOI, PMID, PMCID e OpenAlex ID; deduplicação por identificadores; fallback cauteloso por título/ano com autores em comum e sem conflito de identificadores.
- Remoção recursiva dos campos conhecidos de abstracts/resumos e texto integral; flags de Open Access não geram licença. Licença e URL só são mantidas quando a verificação é explicitamente verdadeira.
- Preservação de estado editorial humano, notas, proveniência, fontes e conflitos bibliográficos; ordenação determinística de bases de dados.
- Endurecidos formatos de entrada para identificadores, autores e tópicos; registrados conflitos entre licenças verificadas.
- Suíte ampliada para 14 testes offline. GitHub Actions aprovou todos os 14 testes em Python 3.12 na execução [#47243598657](https://github.com/2exlab/2exlab.github.io/actions/runs/47243598657), commit de código testado `d132c36ddb2edc3f36c76af4b5d8cdba3471c4c0`.
- PR #45 permanece aberto e baseado na branch documental do PR #44. Nenhuma integração à `main`, alteração no site, deploy, consulta externa ou publicação foi realizada. Próxima etapa: integrar PR #44, atualizar a base do PR #45 para `main` e revisar o diff final antes de integrar a Fase A.


## 2026-12-06 — Correção do fluxo audiovisual: Gemini Notebook, YouTube privado e vidIQ (D-021)
- Registrada a sequência vigente: pacote da esteira editorial → geração no Gemini Notebook (incluindo vídeos longos/documentários quando apropriado) → preservação da direção de arte → upload manual pelo YouTube Studio como Privado → avaliação humana inicial → otimização de metadados com vidIQ → conferência final → autorização explícita para publicação/agendamento.
- vidIQ atua somente depois do envio privado e da avaliação inicial; não é ferramenta de geração nem método de upload. Título, descrição, tags, palavras-chave e metadados devem respeitar o pacote editorial e as fontes.
- Links de afiliados somente quando pertinentes e úteis, com identificação clara da relação comercial; nunca podem influenciar conclusões ou pauta.
- Alinhados os pacotes existentes de Lesecq e EP01 ao procedimento manual: inclusão pela interface do Gemini Notebook, fontes de terceiros apenas para leitura humana (D-014), upload privado pelo YouTube Studio e vidIQ somente após avaliação humana inicial.
- Alinhado também o gerador de novos pacotes editoriais para produzir instruções compatíveis com D-014 e D-021, evitando reintroduzir ingestão de fontes externas por URL ou API.
- Atualizados `MASTER_PROMPT.md` e `AGENTS.md` para que as instruções globais aos agentes não reativem OAuth/API nem conflitem com a sequência manual aprovada.
- Esclarecida em `DECISIONS.md` a precedência da D-021 sobre a permissão geral de integração descrita historicamente na D-011; `PROJECT_CONTEXT.md` distingue a esteira científica do procedimento audiovisual.
- OAuth, sincronização por API e upload automatizado ficam fora do fluxo atual. Investimento financeiro zero e D-014 permanecem vigentes.
- A seção 11.8 do fluxo multiplataforma foi preservada como histórico e marcada como substituída; a seção 11.9 registrava o procedimento então vigente.
- Nota de atualização (15/12/2026): a D-021 é histórico; o fluxo vigente é o da D-028 (produção A1+B4 + Short, upload inicial Privado pelo YouTube Studio, vidIQ como pesquisa/analytics).
- Alteração documental proposta em branch isolada; nenhuma publicação pública, upload de vídeo ou mudança no site foi realizada.


## 2026-12-14 — Apoio Pix nas descrições do YouTube (D-026)
- Definida chamada discreta e obrigatória para apoio voluntário em todas as descrições de vídeos do canal.
- Link canônico: https://2exlab.github.io/sobre/#apoie, seção que já exibe o QR Code Pix e permite copiar o código.
- Esclarecido que a descrição do YouTube recebe o link para a página; não comporta a incorporação da imagem do QR Code.
- Alterações documentais propostas em branch isolada para revisão; nenhuma descrição publicada, vídeo ou configuração do canal foi alterada.


## 2026-12-14 — Símbolo oficial transparente no site (D-027)
- Preparado símbolo vetorial SVG em degradê ciano–verde, sem fundo branco.
- Cabeçalho e rodapé passam a usar o símbolo; o link mantém nome acessível para tecnologias assistivas.
- Favicon substituído pela mesma marca, sem placa branca.
- Sistema de design e arquivos operacionais atualizados.
- Build do PR aprovado (GitHub Actions #714); escala final aprovada pelo fundador: 68 × 68 px no desktop e 60 × 60 px no celular.
- PR #88 integrado à `main` em 2026-12-14 (commit `03724d0a0e687ad660d123384aacc5fd7b7f99ef`).
- Publicação executada em 2026-12-15 pelo workflow `Deploy 2ex-lab to GitHub Pages`, run [#49426751683](https://github.com/2exlab/2exlab.github.io/actions/runs/49426751683); jobs `build` e `deploy` concluídos com sucesso.
- O gatilho `push` foi habilitado temporariamente apenas para cumprir a publicação autorizada e removido após o deploy. A publicação permanece exclusivamente manual.


## 2026-12-15 — Refinamento do cabeçalho e do painel de acessibilidade
- Logo do cabeçalho ajustada para 40 × 40 px, alinhada à altura mínima do botão Acessibilidade; logo do rodapé preservada.
- Painel de acessibilidade fecha ao clicar fora; Escape também fecha o painel e devolve o foco ao summary.
- Favicon ajustado com `viewBox` mais fechado para melhorar a leitura do símbolo em tamanhos pequenos, sem alterar desenho, degradê ou transparência.
- Alteração isolada em branch para build, revisão e publicação autorizada.

## 2026-12-15 — Validação do refinamento do cabeçalho
- Build do HEAD do PR #89 aprovado no GitHub Actions #727: diagnósticos Astro/TypeScript, build Astro e validação de páginas e links internos concluídos com sucesso.
- Fundador aprovou a prévia visual estática desktop/mobile.
- A revisão interativa final no navegador permanece pendente. (Atualização: PR #89 integrado em seguida e deploy #114 executado em 15/12/2026.)

## 2026-12-15 — Integração do PR #89
- PR #89 integrado à `main` por squash após build do HEAD aprovado no GitHub Actions #729 e aprovação visual do fundador.
- Commit de integração: `bf3c971ba8c93276036499f91da7946381eb5f9c`.
- Revisão interativa final no navegador permanece pendente.
- Nenhum deploy foi executado nesta etapa; o deploy posterior da main foi executado no workflow #114 em 15/12/2026 e verificado ao vivo. Publicação permanece manual e depende de autorização explícita.


## 2026-12-18 — Integração das correções de UX, RSS, pesquisa e SEO

- O fundador aprovou a validação visual do escopo das PRs #102 e #104.
- PR #102 integrada por squash no commit `5525d02648fad5844c6ef76c50500e915b949327`: correção de contraste no tema preto, RSS 2.0 com `dc:creator`, documentação de deploy e validação XML/estrutura do feed. Build da `main` aprovado em [#50218464188](https://github.com/2exlab/2exlab.github.io/actions/runs/50218464188).
- A PR #104 ficou com conflito em `src/layouts/BaseLayout.astro` após a integração da #102. O escopo foi reaplicado sobre a nova `main` na PR #107, preservando as correções anteriores e incluindo proveniência OpenAlex/Crossref, testes de regressão, validação de configuração, ajustes de navegação/links e template de PR.
- PR #104 fechada como substituída; sem exclusão de branch ou histórico. PR #107 integrada por squash no commit `c4b9cfdf90404dd875e4dbc86d6d0cd9e343591b`. CI da PR: build [#50218629038](https://github.com/2exlab/2exlab.github.io/actions/runs/50218629038) e metadata-contract [#50218629032](https://github.com/2exlab/2exlab.github.io/actions/runs/50218629032), ambos success. Build pós-merge da `main`: [#50218723988](https://github.com/2exlab/2exlab.github.io/actions/runs/50218723988), success.
- Nenhum deploy de produção, publicação editorial, alteração no YouTube, configuração administrativa, gasto ou serviço pago foi executado.
- Pendências preservadas: regenerar a fila científica antiga da PR #52 após correção de proveniência; resolver via autorização adequada o bloqueio 403 no workflow `test-scientific-records.yml`; executar deploy somente mediante autorização específica.
