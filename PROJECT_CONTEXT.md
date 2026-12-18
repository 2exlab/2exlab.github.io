# PROJECT_CONTEXT — 2ex-lab

**Objetivo:** oferecer a agentes e colaboradores um resumo operacional verificável do projeto, sem depender exclusivamente do histórico de conversas.

## Identificação

- Nome: 2ex-lab.
- Repositório: [2exlab/2exlab.github.io](https://github.com/2exlab/2exlab.github.io).
- Branch principal verificada na criação desta documentação: `main`.
- Site público informado pelo projeto: https://2exlab.github.io/
- Idioma editorial principal: português brasileiro, com alcance e referências internacionais.
- Missão: laboratório independente de investigação e síntese multidisciplinar (research-first, D-031) — ciência, tecnologia, sistemas, UX/HCI, acessibilidade, design universal, neurodiversidade e experiência humana, com 2e/altas habilidades/neurodivergências como eixo central.

## Escopo editorial vigente — ciência, tecnologia e neurodiversidade

O 2ex-lab investiga a interseção entre ciência, tecnologia, saúde, acessibilidade e experiência humana, com foco em dupla excepcionalidade (2e), altas habilidades/superdotação e demais neurodivergências.

A cobertura inclui:
- Evidências científicas, descobertas, cognição, funções executivas, processamento sensorial e neurociência.
- UX, acessibilidade digital, interação humano-computador e design inclusivo.
- Tecnologias assistivas, ferramentas digitais e IA aplicadas a necessidades relacionadas a comunicação, aprendizagem, organização, acesso à informação, autonomia e participação.
- Pesquisa e avaliação crítica de tecnologias: usabilidade, adequação ao público, acessibilidade, eficácia técnica, impacto funcional, privacidade, segurança, custos, riscos e alternativas.
- Contextos de educação, trabalho, vida adulta, inclusão e saúde, sem assumir atribuições clínicas.

**Princípio editorial:** a ciência é o fundamento; tecnologia e UX são frentes de investigação e aplicação; a experiência humana orienta as perguntas e a avaliação.

### Limites de atuação

O projeto não é serviço clínico e não diagnostica, avalia clinicamente indivíduos, prescreve ou trata. Não substitui profissionais habilitados. Não declara eficácia clínica sem evidência adequada e específica. Distingue utilidade percebida, usabilidade, eficácia técnica, impacto funcional e eficácia clínica. Depoimentos e tendências podem orientar perguntas, mas não substituem evidências científicas.

## Arquitetura conhecida

O README do repositório declara:
- Astro para o portal.
- Conteúdo versionado em Markdown/MDX.
- GitHub Pages para publicação.
- GitHub Actions para automação.
- OpenAlex como ponto de partida para descoberta de literatura científica aberta.

Essas informações descrevem a arquitetura documentada. Antes de qualquer alteração, confirme versões, workflows, scripts e configurações nos arquivos atuais.

## Restrições e políticas

- Investimento financeiro: R$ 0, enquanto o fundador não autorizar explicitamente uma mudança.
- Não ativar APIs pagas, faturamento, serviços premium ou ferramentas que exijam cartão.
- Todo artigo público exige verificação de fontes, revisão editorial e aprovação humana.
- Automação pode descobrir pesquisas e preparar dossiês; não deve publicar artigos científicos sem revisão humana.
- Monetização deve ser ética, discreta e identificada; não pode influenciar conclusões científicas.
- Segredos devem permanecer em GitHub Actions Secrets ou mecanismo seguro equivalente, nunca no código.

Consulte as políticas normativas em `docs/zero-cost-policy.md`, `docs/monetization.md` e `docs/evergreen-content.md`.

## Preferências operacionais do fundador

- Reduzir ao mínimo a carga cognitiva, o número de etapas e as solicitações de intervenção manual.
- Considerar disponibilidade de tempo fragmentada e assíncrona.
- Tomar decisões técnicas reversíveis de forma proativa e explicar a recomendação principal.
- Pedir aprovação apenas para decisões com impacto relevante, irreversível, financeiro, de privacidade, editorial ou de produção.
- Fornecer links exatos para inspeção e instruções humanas.
- Não exigir investimento financeiro.
- Não declarar execução ou validação sem evidência.

## Contexto histórico que exige verificação antes de agir

As conversas anteriores registraram:
- Prioridade para auditoria de UX, acessibilidade, responsividade e publicação dos artigos.
- Preferência por manter o site simples e predominantemente textual.
- Remoção do player de áudio para reconsideração futura, por problemas de qualidade e integração.
- Intenção de substituir o Buy Me a Coffee por apoio via QR Code Pix (implementado depois; ver D-026).

Esses pontos são registros históricos de decisões/intenção, não prova do estado atual do código. Verifique o repositório antes de implementar, reintroduzir ou remover qualquer funcionalidade.

## Regra de atualização

Atualize este arquivo somente quando houver mudança duradoura no objetivo, arquitetura, restrições ou contexto operacional. Registre decisões com data em DECISIONS.md e progresso em TASKS.md/CHANGELOG.md.


## Produção audiovisual — diretriz vigente (D-028, 2026-12-15)

A produção audiovisual é uma frente editorial própria, submetida ao rigor científico e aos pilares D-008. Cada episódio parte de pergunta central, público, promessa editorial honesta e dossiê verificado, e é unidade editorial independente de artigo do site (artigo opcional; pauta, pacote/dossiê e fontes verificadas obrigatórios). Fluxo verificado em 14–15/12/2026 (D-028): pauta e pacote/dossiê → produção no padrão aprovado (vozes A1 quentes/lentas, espectro em camadas B4 reativo à narração, fundo preto, "2ex-lab" e título no topo — título longo em duas linhas —, 2560×1440, legendas SRT separadas revisadas, pronúncia "two ex lab", áudio em torno de -14 LUFS, vídeo principal abaixo de 15 minutos) + 1 Short derivado por episódio (1080×1920, legendas incorporadas curtas) → revisão humana integral → upload inicial Privado pelo YouTube Studio → publicação/agendamento somente após autorização explícita do fundador para a versão exata. NotebookLM/Gemini Notebook é apoio opcional de roteiro/pesquisa; BiepBop é experimental, não obrigatório nem validado; vidIQ é pesquisa, SEO, títulos, metadados e analytics, sem upload/publicação comprovados. Investimento zero. Norma: [docs/audiovisual-editorial.md](docs/audiovisual-editorial.md) e [docs/youtube/WORKFLOW.md](docs/youtube/WORKFLOW.md).


## Esteira científica compartilhada — D-011; fluxo audiovisual específico — D-028

A esteira de descoberta e normalização (OpenAlex, Crossref, PubMed e Europe PMC), seleção editorial, dossiês e geração de pacote Markdown compartilhado para artigos e vídeos está integrada à `main` pelas Fases A–D (PRs #46, #49 e #50). Os adaptadores PubMed e Europe PMC foram validados em smoke test real e habilitados na configuração; a descoberta agendada seguinte deve confirmar seu comportamento conjunto em uma execução completa.

O pacote contém somente metadados bibliográficos, identificadores, links, proveniência e informações de acesso/licença quando verificadas. Não inclui abstracts/resumos nem textos integrais de terceiros (D-014). A leitura das publicações originais e a síntese autoral continuam obrigatórias e humanas.

A documentação e o sincronizador local da API oficial Gemini Notebook (PR #60) permanecem no repositório como histórico técnico, mas **OAuth, sincronização por API e ingestão automatizada não fazem parte do fluxo audiovisual vigente**. Não configurar nem executar essa integração sem nova decisão expressa do fundador.

**Fluxo operacional vigente — D-028 (2026-12-15, reconciliação aprovada pelo fundador):** produção no padrão A1+B4 descrito acima, revisão humana integral, upload inicial Privado pelo YouTube Studio e publicação/agendamento somente após autorização explícita para a versão exata. O YouTube Studio é o procedimento de upload e agendamento até outro método ser testado e comprovado. O vidIQ conectado apoia pesquisa, SEO, títulos, metadados e analytics; upload/publicação pelo vidIQ é capacidade alegada e não comprovada, pendente de teste controlado futuro se o fundador quiser. BiepBop permanece experimental e fora do fluxo obrigatório; NotebookLM/Gemini Notebook é apoio opcional de roteiro/pesquisa. Investimento zero e D-014 permanecem obrigatórios. Instruções antigas de fluxo (D-021 e partes revogadas da D-025) são histórico, não procedimento.

## Princípio editorial permanente — paralelo ciência e tecnologia (D-012)

Em todo o 2ex-lab, estabelecer um paralelo entre ciência e tecnologia sempre que for pertinente à pauta e às necessidades das pessoas — sem forçar conexões artificiais. A ciência e as evidências sustentam as afirmações; UX, acessibilidade, tecnologias assistivas, ferramentas digitais e IA entram como possibilidades de aplicação e suporte. Recomendações devem ser contextuais, discretas e não invasivas, com limites, riscos, privacidade, custos e alternativas não digitais explicitados. Não presumir benefício universal nem atribuir eficácia clínica sem evidência apropriada.

A experiência profissional do fundador em UX, gestão de sistemas e tecnologia pode ser apresentada como perspectiva profissional aplicada, claramente separada de evidência científica e de autoridade clínica. Não inventar credenciais nem falar em nome das pessoas neurodivergentes; a experiência humana deve orientar as perguntas e a avaliação.

## Direção de arte audiovisual — baseline confirmado (2026-12-03)

A identidade visual dos vídeos deve manter continuidade a partir da imagem-mestra enviada pelo fundador: estética editorial científica moderna, minimalista e sofisticada; paleta azul-marinho profundo, azul-petróleo e âmbar; tipografia limpa; composição arejada; infográficos verificáveis; tom acolhedor e adulto. A gramática exata de contornos, formas, textura, proporções e códigos HEX depende da inspeção do arquivo original e não deve ser inventada. Norma: seção 13 de docs/audiovisual-editorial.md.

## Distribuição, mensuração e participação (D-023 — 2026-12-11)

A estratégia vigente prioriza descoberta orgânica, RSS e canais editoriais ativos. A inspeção inicial do Search Console retornou zero cliques/impressões nos últimos 28 dias e status “URL is unknown to Google” para a homepage, páginas centrais, sitemap, robots, RSS e seis artigos recentes. Isso não prova ausência absoluta de visitantes; indica que a descoberta orgânica ainda não é mensurável na propriedade consultada.

A propriedade GA4 existe (G-GG6S038SX0), mas sua tag não está instalada no site publicado; PR #31 permanece draft. Não ativar rastreamento sem avaliação específica de privacidade e consentimento. Usar Search Console, YouTube Studio e GitHub Traffic como fontes agregadas.

Na consulta histórica de 11/12/2026, o canal @2exlab aparecia sem vídeos públicos (fotografia daquela data, superada). Estado verificado em 17/12/2026 por leitura pública do canal e das playlists: vídeos de IA (https://youtu.be/oiNVuz0Lrd8) e Autismo e TDAH (https://youtu.be/ACTU9UJq788) públicos e listados nas respectivas playlists após a estreia agendada das 19h (UTC-3), e três playlists públicas (ver seção YouTube abaixo). Os Shorts não têm ID/URL registrados e não foram confirmados publicamente; descrição/linha Pix/duração/legendas não foram confirmadas nesta leitura (HTTP 429 na página do vídeo, sem repetição). Métricas de inscritos/visualizações não são registradas aqui sem fonte verificável. O RSS, sitemap e robots já existem. A biblioteca de recursos, página de participação e nota de privacidade foram integradas à `main` pelo PR #76 em 11/12/2026. O deploy #114 foi executado em 15/12/2026 e verificado ao vivo (/llms.txt, /comece-por-aqui/ e página do tema TDAH). O sitemap foi reenviado ao Search Console em 15/12/2026, aguardando leitura do Google, com conferência prevista para 22/12/2026. Participação inicial é por e-mail e RSS, sem comentários ou formulários públicos.

Normas: docs/distribution-measurement.md, docs/reader-privacy-and-participation.md, docs/monetization.md e D-023 em DECISIONS.md.
A biblioteca /recursos/ também reúne uma seleção inicial, sem comissão, de recursos de acessibilidade documentados oficialmente: Reading mode no Android, recursos de acessibilidade do Windows 11 e Falar Conteúdo da Tela/Seleção no iPhone. Requisitos, limitações e lacunas de privacidade estão registrados em docs/resource-evaluation.md; não há alegação de testes práticos ou eficácia clínica.


## YouTube — regra operacional vigente (D-028, 2026-12-15)

- Pasta canônica exclusiva: docs/youtube/ (README, regras editoriais/visuais, fluxo, modelo de pacote, registro por vídeo e arquitetura de playlists), sempre alinhada à D-028.
- Formato: audiocast minimalista no padrão aprovado — vozes A1 (quentes/lentas), espectro em camadas B4 reativo à narração, fundo preto, "2ex-lab" e título no topo (título longo em duas linhas), 2560×1440, legendas SRT separadas revisadas, pronúncia "two ex lab", áudio em torno de -14 LUFS. Evitar excesso de animação, B-roll, slides e infográficos sem justificativa editorial; não alterar identidade visual/presets aprovados.
- Duração dos vídeos principais: sempre inferior a 15 minutos, com margem de segurança.
- Cada episódio: 1 vídeo principal + 1 Short derivado (1080×1920, legendas incorporadas curtas), com autonomia editorial; o Short direciona ao site 2exlab.github.io e ao vídeo principal quando pertinente.
- Fluxo verificado: pauta e pacote/dossiê com fontes verificadas (artigo do site opcional) → produção → revisão humana integral → upload inicial Privado pelo YouTube Studio → conferência no Studio → publicação/agendamento somente após autorização explícita do fundador para a versão exata. Retirar do ar = tornar Privado, nunca excluir. Comentários só com aprovação do fundador.
- vidIQ: pesquisa, SEO, títulos, metadados e analytics. Upload/publicação pelo vidIQ não está comprovado e não é procedimento disponível. NotebookLM/Gemini Notebook: apoio opcional de roteiro/pesquisa. BiepBop: experimental, não obrigatório nem validado.
- Playlists reais reverificadas publicamente em 17/12/2026: Descobertas científicas — https://www.youtube.com/playlist?list=PLEEzynsBjVkg (episódio Autismo e TDAH público); Tecnologia que inclui — https://www.youtube.com/playlist?list=PLYcNs-mVkMqU (vídeo de IA público); O QUE É? — Glossário 2e & Neurodiversidade — https://www.youtube.com/playlist?list=PLAru4_QDo1j4 (pública, vazia, estreia prevista para jan/2027).
- A verificação avançada do YouTube constava pendente nos registros de 14–15/12/2026 e não foi reverificada no Studio nesta atualização; enquanto pendente, bloqueia comentário fixado, links clicáveis e vídeo relacionado do Short.
- Gate de agendamento pendente de decisão do fundador: `docs/youtube/EDITORIAL_MASTER.md` §12 (agendamento após aprovação do episódio, sem nova pergunta) × `docs/youtube/WORKFLOW.md` §7 (autorização explícita da versão exata, incluindo data/hora). Até a decisão, não presumir ampliação de autorização.
- Descrições incluem o apoio Pix da D-026: "Apoie voluntariamente o 2ex-lab: https://2exlab.github.io/sobre/#apoie". Investimento zero e revisão humana permanecem obrigatórios.
## Posicionamento profissional do fundador — Sistemas, UX e Neurodiversidade (D-029, 2026-12-16)

O fundador é Gestor de Sistemas e UX Sênior, com trajetória em tecnologia, experiência do usuário e arquitetura de soluções. Essa experiência é a perspectiva transversal do editorial, nas dimensões ciência e neurodiversidade; UX, sistemas e design universal; tecnologia que inclui; e experiência humana e sistemas — sem substituir os pilares D-008/D-012 nem obrigar análise tecnológica em todas as pautas. Protocolo: distinguir evidência científica, análise profissional, experiência vivida e hipótese/proposta. A experiência vivida no contexto da neurodiversidade familiar pode orientar perguntas, não é qualificação clínica nem evidência populacional, e informações pessoais e de saúde de familiares permanecem privadas, salvo autorização específica para cada uso. Não inventar anos de experiência ou credenciais. Documento canônico: `docs/founder-professional-positioning.md`.

## Arquitetura research-first (D-031, 2026-12-16)

Research Engine → dossiês → blog (biblioteca central) → YouTube (distribuição audiovisual, D-030) → outros canais complementares. Quatro domínios de pesquisa no cadastro único `config/research-topics.json`: A ciência/inteligência/neurodiversidade (18 temas anteriores preservados), B UX/HCI/experiência, C gestão/engenharia/arquitetura de sistemas, D acessibilidade/design universal, mais interseções explícitas. OpenAlex primário; Crossref enriquecimento por DOI; PubMed/Europe PMC restritos a tópicos que tocam o domínio A; referenciais normativos/técnicos registrados separadamente da literatura. Integrado à `main` pelo PR #98 em 16/12/2026; o primeiro ciclo real de coleta com a configuração v4 e a fila `data/discovery/inbox.json` na `main` ainda não estão evidenciados. Documento canônico: `docs/research-engine.md`.

## Estado operacional verificado (17/12/2026, America/Recife)

- `main` em `24bf0f4` ("docs: plano de saneamento integral do 2ex-lab"), após merge da PR #101 por `2exlab` em 18/12/2026 01:55 UTC. PRs #102 (contraste do tema preto, RSS `dc:creator`, `docs/deployment.md`), #104 (lote B de saneamento CI/pesquisa/SEO/UX) e #105 (lote C, reconciliação de governança) permanecem draft, com check `build` success verificado em 17/12/2026; merge e deploy são gates separados. A Issue #103 registra o mandato de execução continuada e permanece aberta, sem autorizar merge, deploy ou publicação.
- Página pública Sobre já reflete os PRs #99/#100 (Identidade Textual v2.0, canal oficial no YouTube, nome curto do recebedor Pix no texto), evidenciando deploy posterior; o run correspondente não foi identificado nesta verificação.
- PRs abertas: #31 (GA4, bloqueada por privacidade), #52/#53 (inbox/dossiê históricos), #75 (editorial), #78 (HyperFrames histórico), #79–#81 (Dependabot), #83/#86 (pacotes editoriais), #102, #104 e #105 (drafts do saneamento, CI `build` success em 17/12/2026). Classificação e gates em TASKS.md; nenhum merge decorre desta fotografia.


## Estado operacional verificado — 18/12/2026 após integração das PRs #102 e #107

- `main`: `c4b9cfdf90404dd875e4dbc86d6d0cd9e343591b`.
- PR #102 integrada por squash (`5525d02648fad5844c6ef76c50500e915b949327`); correções de contraste do tema preto, RSS `dc:creator`, documentação de deploy e validação estrutural do feed estão na `main`.
- PR #104 fechada como substituída após conflito de merge com a integração da #102; seu escopo foi reaplicado sem perda de trabalho na PR #107.
- PR #107 integrada por squash (`c4b9cfdf90404dd875e4dbc86d6d0cd9e343591b`): proveniência OpenAlex/Crossref, testes de regressão e classificação, ajustes de UX/SEO e template de PR. Build e metadata-contract do PR passaram; build pós-merge da `main` também passou.
- A validação visual do fundador para o escopo das PRs #102/#104 foi aprovada em 18/12/2026.
- Nenhum deploy de produção foi executado após essas integrações. O build da `main` não equivale a deploy; publicação permanece manual e exige autorização específica.
- Pendências imediatas: regenerar a fila científica antiga (PR #52) após correção de proveniência; resolver o bloqueio 403 de escrita em `.github/workflows/test-scientific-records.yml` sem contornar controles; continuar as demais fases do Plano de Saneamento Integral conforme evidências e gates documentados.


## Estado operacional verificado — 18/12/2026 após integração das PRs #102 e #107

- `main`: `c4b9cfdf90404dd875e4dbc86d6d0cd9e343591b`.
- PR #102 integrada por squash (`5525d02648fad5844c6ef76c50500e915b949327`); correções de contraste do tema preto, RSS `dc:creator`, documentação de deploy e validação estrutural do feed estão na `main`.
- PR #104 fechada como substituída após conflito de merge com a integração da #102; seu escopo foi reaplicado sem perda de trabalho na PR #107.
- PR #107 integrada por squash (`c4b9cfdf90404dd875e4dbc86d6d0cd9e343591b`): proveniência OpenAlex/Crossref, testes de regressão e classificação, ajustes de UX/SEO e template de PR. Build e metadata-contract do PR passaram; build pós-merge da `main` também passou.
- A validação visual do fundador para o escopo das PRs #102/#104 foi aprovada em 18/12/2026.
- Nenhum deploy de produção foi executado após essas integrações. O build da `main` não equivale a deploy; publicação permanece manual e exige autorização específica.
- Pendências imediatas: regenerar a fila científica antiga (PR #52) após correção de proveniência; resolver o bloqueio 403 de escrita em `.github/workflows/test-scientific-records.yml` sem contornar controles; continuar as demais fases do Plano de Saneamento Integral conforme evidências e gates documentados.
