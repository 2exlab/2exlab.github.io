# DECISIONS — Registro de decisões do 2ex-lab

Este arquivo registra decisões duradouras e sua justificativa. Não substitui a inspeção do estado atual do código.

## Decisões vigentes

### D-001 — Investimento financeiro zero
- **Decisão:** operar com orçamento financeiro de R$ 0 até autorização expressa do fundador.
- **Justificativa:** restrição estrutural do projeto.
- **Consequência:** não ativar serviços pagos, APIs com cobrança, faturamento ou ferramentas que exijam cartão.
- **Referência:** `docs/zero-cost-policy.md`.

### D-002 — Revisão humana obrigatória
- **Decisão:** conteúdo científico preparado com auxílio de IA só pode ser publicado após verificação das fontes, revisão editorial e aprovação humana.
- **Justificativa:** preservar rigor científico, responsabilidade editorial e confiança.
- **Referência:** README.md e políticas editoriais.

### D-003 — Ciência como eixo editorial (substituída)
- **Estado:** substituída pela D-008 em 2026-12-03.
- **Decisão histórica:** priorizar pesquisas, artigos acadêmicos e descobertas sobre 2e e neurodivergências; IA e tecnologias assistivas entram como suporte contextual.
- **Justificativa histórica:** manter identidade e autoridade temática do 2ex-lab.
- **Nota:** a ciência permanece como fundamento metodológico na D-008, mas tecnologia, UX e acessibilidade passam a ser frentes editoriais explícitas.

### D-004 — Arquitetura simples e estática
- **Decisão:** preservar a arquitetura documentada baseada em Astro, Markdown/MDX, GitHub Pages e GitHub Actions, salvo necessidade técnica demonstrável.
- **Justificativa:** reduzir custo, manutenção e dependências.
- **Nota:** confirmar implementação real antes de mudanças.

### D-005 — Player de áudio em pausa
- **Decisão histórica:** o fundador pediu a remoção do player de áudio e adiamento do recurso até existir alternativa gratuita, simples e de qualidade.
- **Condição:** não reintroduzir sem nova decisão e testes.
- **Verificação:** confirmar o estado atual do site antes de qualquer alteração.

### D-006 — Apoio via Pix em avaliação (histórico)
- **Decisão histórica/intenção:** avaliar QR Code Pix como substituto do Buy Me a Coffee.
- **Condição histórica:** confirmar artefato, implementação, exibição em dispositivos móveis e aprovação antes de publicar.
- **Nota de atualização (15/12/2026):** o apoio via Pix foi implementado e publicado na página Sobre; para descrições do YouTube vale a D-026. Esta decisão permanece como histórico.

### D-007 — Documentação operacional para agentes
- **Decisão:** manter um protocolo mestre e arquivos de contexto, decisões, tarefas e alterações no repositório.
- **Justificativa:** facilitar continuidade entre sessões e ferramentas, reduzir repetição e preservar decisões.
- **Implementação inicial:** branch `chore/agent-operating-system`. Nota factual: o sistema de documentação foi integrado à `main` pelo PR #29 (ver CHANGELOG); a condição histórica acima está cumprida.

### D-008 — Ciência, tecnologia e neurodiversidade: posicionamento editorial ampliado
- **Estado:** aprovada pelo fundador e integrada à `main` em 2026-12-03 pelo PR #34 (squash commit `896ebdcc800c0245274510f23d5e6104d01c04f3`). Build do PR #34 e build/deploy da `main` concluíram com sucesso.
- **Decisão:** posicionar o 2ex-lab na interseção entre ciência, tecnologia, saúde, acessibilidade e experiência humana, mantendo 2e e demais neurodivergências como foco temático.
- **Fundamento:** a ciência e a qualidade das evidências continuam sendo a base de toda afirmação; tecnologia, UX, acessibilidade e interação humano-computador são frentes de investigação e aplicação, não apenas temas periféricos.
- **Frentes:** pesquisa científica; UX e design inclusivo; tecnologias assistivas e ferramentas digitais; IA aplicada de forma contextual; investigação de usabilidade, acessibilidade, privacidade, segurança, custo, eficácia técnica e impacto funcional.
- **Limites:** o projeto não diagnostica, avalia clinicamente indivíduos, prescreve ou trata, nem substitui profissionais habilitados. Não afirma eficácia clínica sem evidência apropriada. Deve distinguir utilidade percebida, usabilidade, eficácia técnica, impacto funcional e eficácia clínica.
- **Experiência humana:** relatos e participação de pessoas neurodivergentes ajudam a formular perguntas e avaliar contexto, mas não substituem evidências científicas.
- **Princípio orientador:** “A ciência fundamenta. A tecnologia possibilita. A experiência humana orienta.”
- **Consequência:** atualizar MASTER_PROMPT, AGENTS, PROJECT_CONTEXT e políticas editoriais; não alterar automaticamente categorias, identidade visual, artigos ou páginas públicas nesta etapa.

### D-011 — Esteira científica integrada ao NotebookLM
- **Estado:** aprovada pelo fundador em 2026-12-03; Fases A–D implementadas e integradas à main pelo PR #50 em 2026-12-04; Fase E (validação operacional com pauta real e revisão humana) permanece pendente.
- **Decisão:** conectar o fluxo de descoberta e curadoria científica do 2ex-lab à preparação de conteúdo para NotebookLM por meio de uma esteira automatizada. A esteira descobre literatura em Crossref, OpenAlex, PubMed e Europe PMC; seleciona e deduplica resultados; verifica metadados, fontes e acesso/licença; gera dossiês científicos rastreáveis; e prepara um pacote Markdown compartilhado por artigo e vídeo, com brief editorial, fontes, referências, limitações, estruturas narrativas, roteiro e direção visual. O pacote contém somente metadados, links e informações de licença verificadas; não copia abstracts/resumos nem textos integrais de terceiros, conforme D-014.
- **Entrega ao NotebookLM:** disponibilizar um pacote por episódio em uma única página/link Markdown ou HTML para reduzir a inclusão a uma única ação manual quando a conta pessoal não oferecer API oficial adequada. Não presumir sincronização automática do site nem exigir que o fundador copie e organize fontes individualmente.
- **Integração (regra histórica geral):** somente API oficial, gratuita e autorizada poderia automatizar a inclusão direta no NotebookLM. No fluxo vigente (D-028), NotebookLM/Gemini Notebook é apenas apoio opcional de roteiro/pesquisa: não configurar OAuth, sincronização por API ou automação de ingestão sem nova decisão expressa.
- **Prioridade técnica:** Fases A–D implementadas e integradas. A próxima etapa é a Fase E: executar descoberta real, realizar seleção humana, gerar um pacote real e conferir uma amostra; não ampliar a automação antes de validar qualidade e esforço operacional.
- **Limites:** NotebookLM é apoio opcional de roteiro/pesquisa (D-028), não produtor canônico nem fonte de autoridade científica. Checagem das fontes, revisão humana de cada formato e autorização explícita antes de publicar continuam obrigatórias. Investimento financeiro permanece R$ 0.
- **Referências:** `docs/editorial-multiformat-pipeline.md`, `docs/audiovisual-editorial.md` e tarefas P0 em `TASKS.md`.

## Como registrar novas decisões

Adicione identificador sequencial, data, estado (proposta, aprovada, substituída), decisão, justificativa, consequências e links para alterações relacionadas. Não reescreva silenciosamente decisões históricas; registre quando forem substituídas.


### D-009 — Segurança proporcional à arquitetura estática
- **Estado:** aprovada para implementação incremental em 2026-12-03; configurações globais do GitHub ainda precisam de confirmação na interface da conta e do repositório.
- **Decisão:** adotar defesa em camadas usando primeiro os recursos nativos gratuitos do GitHub, controles mínimos no GitHub Actions, atualização de dependências e canal privado de comunicação de vulnerabilidades.
- **Escopo atual:** o site é estático e não possui autenticação, comentários, formulários públicos ou upload. Portanto, antivírus tradicional no frontend e antispam/CAPTCHA não são controles aplicáveis neste momento.
- **Dependências npm:** não habilitar atualizações automatizadas npm nem auditoria de dependências no CI até gerar e validar um `package-lock.json` genuíno e reproduzível. Não fabricar lockfile.
- **GitHub Actions:** iniciar Dependabot para o ecossistema `github-actions`; manter permissões mínimas por workflow e avaliar CodeQL sem duplicar configuração automática já habilitada pela interface.
- **Hospedagem:** manter GitHub Pages e HTTPS. Não adicionar serviços externos, proxy, WAF ou hospedagem alternativa sem autorização expressa. Não presumir que arquivos `_headers` funcionem no GitHub Pages.
- **Antispam e análise de arquivos:** reavaliar quando forem introduzidos formulários, comentários, cadastro ou upload público.
- **Privacidade:** receber relatos de vulnerabilidade pelo contato institucional, sem publicar detalhes sensíveis antes de análise e correção coordenada.


### D-010 — Produção audiovisual como frente editorial própria
- **Estado:** aprovada pelo fundador para registro operacional em 2026-12-03.
- **Decisão:** tratar audiovisual como frente editorial própria do 2ex-lab, integrada à D-008 e ao fluxo multiplataforma, com rigor científico equivalente ao conteúdo escrito e contribuição narrativa/visual específica.
- **Critérios:** pergunta central, público, pilar editorial, promessa honesta, dossiê científico verificado, narrativa autoral, formato escolhido conforme a pauta, identidade visual consistente e acessibilidade desde o roteiro.
- **Ferramentas:** IA e NotebookLM são auxiliares opcionais, nunca autoridade científica nem substitutos de checagem/revisão. Manter investimento zero e verificar limites, privacidade, exportação e risco de cobrança.
- **Revisão/publicação:** cada peça (roteiro, áudio, vídeo, Short, thumbnail, descrição e legendas) exige revisão humana apropriada. Nenhuma publicação ou programação sem autorização explícita do fundador.
- **Sequenciamento:** validar um episódio principal antes de escalar Shorts, podcast/Spotify ou novas plataformas. A pauta do primeiro episódio será escolhida após triagem e pesquisa, não presumida a partir de listas históricas.
- **Referência normativa:** `docs/audiovisual-editorial.md` e `docs/editorial-multiformat-pipeline.md`.

### D-012 — Paralelo permanente entre ciência e tecnologia e perspectiva profissional do fundador

- **Data:** 2026-12-03.
- **Estado:** aprovada pelo fundador e vigente na `main` (nota factual de 17/12/2026; a redação original foi registrada em branch/PR para revisão humana antes da integração).
- **Decisão:** em todo o projeto 2ex-lab, estabelecer um paralelo entre ciência e tecnologia sempre que houver pertinência real para a pauta e para necessidades humanas. A conexão não deve ser forçada nem deslocar o foco de 2e e demais neurodivergências.
- **Aplicação:** usar UX, acessibilidade, interação humano-computador, tecnologias assistivas, ferramentas digitais e IA como suporte possível, sempre com análise contextual, não invasiva e orientada à autonomia das pessoas.
- **Rigor:** separar evidência científica, interpretação editorial, experiência profissional, relatos, hipóteses e opinião. Avaliar adequação, população/contexto, limitações, privacidade, segurança, custos e alternativas não digitais. Não inferir eficácia clínica a partir de usabilidade, popularidade ou utilidade percebida.
- **Lugar de fala profissional:** a experiência profissional do fundador em UX, gestão de sistemas e tecnologia pode contribuir como perspectiva autoral aplicada, identificada com transparência e sem ser apresentada como evidência científica, credencial clínica ou representação universal das vivências neurodivergentes. Não inventar títulos ou credenciais biográficas; confirmar qualquer descrição pública.
- **Princípio:** a ciência sustenta as afirmações; a experiência profissional ajuda a analisar soluções; as pessoas e suas necessidades orientam a aplicação.
- **Abrangência:** artigos, vídeos, redes, análises de ferramentas, UX, acessibilidade, recomendações e comunicação institucional.

### D-013 — Direção de arte audiovisual consistente
- **Estado:** aprovada pelo fundador para registro operacional em 2026-12-03.
- **Decisão:** adotar uma direção de arte única e consistente para imagens, cenas, thumbnails e materiais audiovisuais do 2ex-lab, tomando a imagem de referência enviada pelo fundador como matriz visual.
- **Baseline confirmado:** estética editorial científica moderna, minimalista e sofisticada; azul-marinho profundo, azul-petróleo e âmbar; tipografia legível, composição arejada, infográficos verificáveis e tom acolhedor/adulto.
- **Fidelidade:** detalhes técnicos da referência (HEX, traços, geometria, textura, proporções e tipografia) só serão fixados após inspeção do arquivo original; não inventar nem afirmar correspondência exata sem essa inspeção.
- **Consequências:** usar um bloco-base de prompt e regras de continuidade em todos os quadros; evitar B-roll genérico, clichês sobre neurodivergência e mistura de estilos; manter acessibilidade e revisão humana.
- **Referência:** seção 13 de docs/audiovisual-editorial.md e docs/video-ep01-production.md.

### D-014 — Política conservadora de reutilização de conteúdo científico
- **Data:** 2026-12-03.
- **Estado:** aprovada expressamente pelo fundador; vigente para a implementação inicial da esteira científica.
- **Decisão:** coletar e armazenar somente metadados bibliográficos, identificadores, links para as fontes originais e informações de acesso/licença quando verificadas. Não copiar, armazenar nem republicar abstracts/resumos de terceiros ou textos integrais de artigos.
- **Verificação de direitos:** não presumir que metadados, abstracts, acesso aberto ou disponibilidade gratuita autorizem reprodução. Registrar a licença e sua URL somente quando confirmadas na fonte; ausência ou ambiguidade deve permanecer como “não verificada”, sem inferência.
- **Síntese editorial:** o 2ex-lab poderá produzir texto original após leitura e verificação humana da fonte, com atribuição, links e rastreabilidade; isso não autoriza reproduzir trechos protegidos.
- **Abrangência:** adaptadores OpenAlex, Crossref, PubMed e Europe PMC; inbox de descoberta; dossiês; pacotes editoriais para artigos e audiovisual.
- **Consequências técnicas:** campos de abstracts e full text não serão persistidos nem enviados a geradores; flags OA são apenas indicadores de acesso, não licença. Testes devem garantir ausência de conteúdo textual protegido no armazenamento e nos artefatos gerados.
- **Revisão:** qualquer mudança exige nova decisão explícita do fundador e análise de direitos por fonte/conteúdo.
- **Referência:** PR #44 e `docs/scientific-dossier-pipeline-plan.md`.


### D-021 — Fluxo audiovisual: Gemini Notebook, avaliação privada e otimização vidIQ (histórico)
- **Data:** 2026-12-06.
- **Estado:** histórico. Aprovado à época pelo fundador; substituído como procedimento vigente pela D-028 (15/12/2026). O texto abaixo é preservado como registro, não como instrução atual: em especial, o Gemini Notebook não é mais o gerador canônico do vídeo e documentários longos não são o padrão (vídeos principais abaixo de 15 minutos, D-025/D-028).
- **Decisão:** a esteira editorial científica do 2ex-lab prepara o pacote completo do episódio; o Gemini Notebook/NotebookLM gera o vídeo a partir desse pacote. O formato não fica restrito a Shorts: vídeos principais e documentários mais longos são permitidos e devem ter duração adequada à pergunta, à evidência e à narrativa.
- **Direção de arte:** preservar a direção de arte já aprovada e registrada nos guias e no pacote de cada episódio. O Gemini Notebook não deve impor automaticamente uma estética própria nem alterar paleta, tipografia, composição, tom, continuidade visual ou critérios de acessibilidade.
- **Sequência operacional:** (1) esteira editorial prepara pesquisa, dossiê, roteiro, fontes permitidas, direção visual e orientações de metadados; (2) fundador gera o vídeo no Gemini Notebook; (3) vídeo é enviado manualmente pelo YouTube Studio com visibilidade **Privado**, sem agendamento, para avaliação; (4) após a avaliação humana inicial, vidIQ apoia a otimização de título, descrição, tags, palavras-chave e demais metadados disponíveis, além da inclusão de links para fontes, artigo de origem e links de afiliados quando forem genuinamente pertinentes; (5) metadados e links passam por conferência final; (6) somente autorização explícita do fundador permite tornar público ou agendar.
- **Papel do vidIQ:** ferramenta de otimização posterior ao envio privado e à avaliação inicial; não é gerador do vídeo nem método de upload. Não pode alterar conclusões científicas, ressalvas, promessa, escopo ou direção de arte. Toda recomendação substantiva retorna ao editorial.
- **Afiliados:** links somente quando houver relação real com o tema e utilidade para a audiência; nunca influenciam pauta, conclusão ou recomendação científica. Identificar claramente a natureza comercial/afiliada conforme as regras aplicáveis. Não inserir links por obrigação ou quando não houver pertinência.
- **Restrições:** investimento financeiro zero; usar somente recursos gratuitos já disponíveis; sem OAuth, sincronização por API, automação de upload, Vercel ou novas integrações nesta sequência. Preservar D-014: não copiar abstracts nem textos integrais protegidos para o pacote ou para ferramentas externas; usar metadados, links e licenças verificadas.
- **Revisão:** a avaliação privada não equivale à autorização de publicação. Revisar conteúdo, narração, imagens, legendas, acessibilidade, metadados, links e disclosures antes de pedir autorização final.
- **Referências:** docs/editorial-multiformat-pipeline.md seção 11.9; docs/audiovisual-editorial.md; tarefas P0 em TASKS.md.


### D-022 — Delegação condicional para preparação e publicação editorial
- **Data:** 2026-12-11.
- **Estado:** autorização operacional expressa pelo fundador em 2026-12-11; revisão humana e autorização individual dos seis artigos foram confirmadas pelo fundador, com integração e deploy concluídos.
- **Decisão:** o fundador autoriza o agente a conduzir, sem interrupções desnecessárias, descoberta, triagem, leitura das fontes, síntese autoral, dossiês, pacotes editoriais, testes automatizados e preparação de PRs; também autoriza a integração e publicação de artigos que cumpram os critérios editoriais e científicos já aprovados.
- **Condição obrigatória:** esta delegação não substitui nem revoga a D-002. Cada artigo continua exigindo verificação das fontes, revisão editorial e aprovação humana real antes de receber status `approved` ou `published`. O campo `humanReviewedBy` só pode identificar uma pessoa que efetivamente revisou e aprovou aquele artigo.
- **Publicação:** após a aprovação humana de cada artigo, o agente pode executar as etapas técnicas de integração e publicação que estiverem disponíveis, respeitando a política de deploy manual. Se a interface de execução do workflow não estiver disponível ao agente, a ação manual mínima do fundador será solicitada.
- **Execução confirmada em 2026-12-11:** seis artigos foram integrados à `main` pelos PRs #68, #71 e #72, com metadados de revisão humana, e o workflow manual de GitHub Pages concluiu com sucesso na execução #48810812433. A verificação HTTP independente das rotas ficou pendente à época por limitação de DNS no ambiente; deploys posteriores foram executados e o deploy #114 (15/12/2026) foi verificado ao vivo.
- **Restrições inalteradas:** investimento financeiro zero, D-014 (não copiar abstracts/textos integrais de terceiros), revisão humana obrigatória, sem publicação automática e sem deploy sem autorização/validação.

### D-023 — Distribuição, mensuração e participação de leitores com privacidade desde a concepção

- **Data:** 2026-12-11.
- **Estado:** aprovada pelo fundador; implementação integrada à `main` pelo PR #76 em 11/12/2026, sem deploy automático (nota factual de 17/12/2026).
- **Decisão:** ampliar distribuição e sustentabilidade financeira sem comprometer independência editorial, privacidade, custo zero ou baixa manutenção.
- **Mensuração:** não instalar GA4, pixels, remarketing ou rastreadores comportamentais no site nesta fase. Manter PR #31 em draft até avaliação específica de finalidade, minimização, retenção, consentimento e transparência. Usar Search Console, YouTube Studio e GitHub Traffic como fontes agregadas complementares, sempre com período e limitações.
- **Distribuição:** priorizar busca orgânica, sitemap, RSS, compartilhamento direto e canais efetivamente ativos. Não inventar perfis, audiência ou métricas. Seguir D-028 para audiovisual.
- **Participação:** começar por e-mail (mailto) e RSS. Não implantar comentários, cadastro, formulários públicos ou upload nesta fase. Não solicitar laudos, prontuários, dados de crianças ou informações sensíveis de saúde. Relatos não substituem evidência e não serão publicados de forma identificável sem autorização específica.
- **Recursos e monetização:** biblioteca reúne funções de acessibilidade documentadas oficialmente, sem comissão, e recomendações ligadas a artigos publicados e avaliadas editorialmente. Links afiliados exigem disclosure claro, finalidade, público, limitações, acessibilidade, privacidade, custo, alternativas e data de verificação. Não aceitar inserções pagas.
- **Produtos e serviços próprios:** guias e produtos digitais dependem de validação de demanda; serviços dependem de escopo, qualificação, preço e condições claramente definidos antes de oferta pública. Não fazer promessas clínicas.
- **Referências:** docs/distribution-measurement.md, docs/reader-privacy-and-participation.md e docs/monetization.md.


### D-024 — Terceira esteira audiovisual: tecnologia, acessibilidade e reviews responsáveis

- **Data:** 2026-12-14.
- **Estado:** aprovada pelo fundador e integrada à documentação operacional do projeto via PR #84.
- **Decisão:** além da esteira principal de descobertas científicas e da coleção evergreen **O QUE É? — Glossário 2e & Neurodiversidade**, o canal poderá operar uma terceira esteira audiovisual de descoberta, análise crítica e review de produtos, serviços e soluções de IA, acessibilidade, design universal, UX inclusiva e tecnologias assistivas.
- **Posicionamento:** a esteira deve partir de necessidades reais de pessoas 2e e neurodivergentes e permanecer na interseção entre ciência, tecnologia, saúde, acessibilidade e experiência humana. Não transformar o 2ex-lab em canal genérico de tecnologia ou vitrine promocional. Nome de trabalho da playlist: **Tecnologia que inclui**.
- **Métodos de avaliação:** distinguir explicitamente teste prático, análise documental e demonstração do fornecedor. Registrar versão, plano, dispositivo, idioma, tarefas e data quando testado. Nunca inventar experiência, métricas ou funcionalidades; se não houver acesso gratuito, não comprar nem assumir trial com cobrança.
- **Critérios mínimos:** necessidade e público; acessibilidade e UX; compatibilidade; privacidade e segurança/LGPD; dados e uso de IA; custo total e limites do plano gratuito; evidências; riscos; limitações; alternativas gratuitas/não digitais; data da verificação.
- **Limites de saúde:** não diagnosticar, prescrever ou tratar; não converter depoimentos, usabilidade ou demonstrações em evidência de eficácia clínica. Distinguir utilidade percebida, usabilidade, desempenho técnico, impacto funcional e eficácia clínica.
- **Monetização:** afiliados e produtos/serviços próprios são permitidos somente quando pertinentes e úteis, com disclosure claro no vídeo e na descrição, sem custo adicional para o público quando aplicável. Comissão, produto recebido ou parceria não podem influenciar pauta, nota, conclusão, ranking ou omissão de limitações. Não aceitar pagamento por review positivo, patrocínio ou publieditorial nesta fase. Produtos próprios exigem escopo, preço, condições e limites transparentes e não podem prometer resultados clínicos.
- **Restrições:** investimento financeiro zero; não comprar produtos, ativar assinaturas, cadastrar cartão, assumir trials com renovação ou criar novas integrações sem autorização expressa. Não recomendar compra como requisito para inclusão ou autonomia.
- **Operação:** seguir D-028 (pauta e pacote/dossiê verificados, produção no padrão A1+B4, revisão humana integral, upload inicial Privado pelo YouTube Studio e autorização explícita para publicar/agendar). A nova esteira é complementar e não desloca a prioridade da pesquisa científica; não há quota fixa de reviews.
- **Referências:** seção 14 de docs/audiovisual-editorial.md e seção 7 de docs/monetization.md.


### D-025 — Audiocast minimalista e fluxo de upload pelo vidIQ (partes revogadas)

- **Data:** 2026-12-14.
- **Estado:** aprovada pelo fundador para registro documental; parcialmente revogada pela D-028 (15/12/2026). Permanecem vigentes o audiocast minimalista e o limite abaixo de 15 minutos. Estão revogadas as partes que presumiam upload pelo vidIQ: o procedimento verificado de upload/agendamento é o YouTube Studio, e o vidIQ é pesquisa, SEO, títulos, metadados e analytics. O texto original abaixo é preservado como histórico nas partes revogadas.
- **Decisão visual:** o formato padrão dos vídeos do canal é audiocast minimalista, com áudio/narração como protagonista e acompanhamento visual discreto. Os vídeos recentes enviados e avaliados pelo fundador são a referência concreta. Não adotar por padrão slides densos, B-roll, infográficos ou animações constantes.
- **Duração:** vídeos principais devem ter menos de 15 minutos, com margem de segurança.
- **Fluxo (histórico, revogado pela D-028):** pacote editorial e científico → Gemini Notebook/NotebookLM → aprovação humana do vídeo completo → vidIQ para preparar/taguear metadados e realizar o upload ao YouTube em modo **Privado** → conferência do upload e metadados → autorização explícita para publicar ou agendar. Procedimento vigente: ver D-028.
- **Limite de autorização:** aprovação do vídeo significa autorização para avançar com metadados e upload privado; não significa autorização para publicação pública ou agendamento. Cada versão de metadados deve ser conferida antes do envio; a publicação exige aprovação explícita posterior.
- **Precedência (histórica):** à época, a D-025 substituiu partes conflitantes da D-021. Desde 15/12/2026, a precedência do fluxo audiovisual é da D-028, que prevalece sobre a D-021 e sobre as partes revogadas desta decisão. Os registros antigos permanecem como histórico, não como procedimento vigente.
- **Documentação canônica:** docs/youtube/README.md, EDITORIAL_RULES.md, WORKFLOW.md, EPISODE_PACKAGE_TEMPLATE.md e VIDEO_LOG_TEMPLATE.md.
- **Restrições preservadas:** investimento financeiro zero, sem OAuth/API própria, sem publicação sem autorização explícita, revisão humana obrigatória e direitos/privacidade respeitados (ver D-028).


### D-026 — Link de apoio via Pix obrigatório nas descrições do YouTube

- **Data:** 2026-12-14.
- **Estado:** aprovada pelo fundador; implementação documental integrada à `main` pelo PR #85 (commit `d618590`) (nota factual de 17/12/2026).
- **Decisão:** toda descrição de vídeo do canal 2ex-lab deve incluir uma chamada discreta para apoio voluntário, com link direto para a seção de apoio via Pix da página Sobre: https://2exlab.github.io/sobre/#apoie.
- **Implementação:** a página vinculada já apresenta o QR Code Pix e a opção de copiar o código Pix. A descrição do YouTube deve conter o link, não uma tentativa de incorporar a imagem do QR Code, pois descrições não exibem imagens incorporadas.
- **Texto-base:** “Apoie voluntariamente o 2ex-lab: https://2exlab.github.io/sobre/#apoie”.
- **Limites:** apoio opcional, sem conteúdo exclusivo, pressão, urgência artificial ou influência sobre pauta, evidências e conclusões. O link deve ser conferido nos metadados de cada vídeo.
- **Referências:** docs/youtube/EDITORIAL_RULES.md, docs/youtube/WORKFLOW.md, docs/youtube/EPISODE_PACKAGE_TEMPLATE.md e docs/monetization.md.


### D-027 — Uso do símbolo oficial 2ex-lab no site

- **Data:** 2026-12-14.
- **Estado:** aprovada pelo fundador, integrada pelo PR #88 e publicada no GitHub Pages em 2026-12-15 (Actions run #112, jobs `build` e `deploy` concluídos com sucesso).
- **Decisão:** substituir o wordmark textual no cabeçalho e rodapé pelo símbolo oficial enviado pelo fundador, com fundo transparente para adaptação aos temas de leitura.
- **Favicon:** utilizar o mesmo símbolo, também sem fundo branco; o SVG pode usar enquadramento mais fechado para maximizar a área útil em tamanhos pequenos, sem modificar a identidade gráfica.
- **Acessibilidade:** preservar o nome acessível do link para a página inicial; a imagem interna é decorativa e recebe `alt=""`.
- **Arquivos canônicos:** `public/logo-2ex-lab.svg`, `public/favicon.svg` e regras em `docs/design-system.md`.
- **Escala aprovada:** símbolo em 68 × 68 px no desktop e 60 × 60 px no celular, alinhado verticalmente à linha do menu. Nota de atualização (15/12/2026): o PR #89 ajustou a logo do cabeçalho para 40 × 40 px, equivalente à altura do botão Acessibilidade, preservando a do rodapé; conferir a escala vigente no código/design system antes de alterar.
- **Limites:** não alterar o restante da paleta, tipografia, navegação ou identidade audiovisual; deploy autorizado explicitamente pelo fundador em 2026-12-14.


### D-028 — Fluxo audiovisual verificado: produção A1+B4, YouTube Studio e vidIQ como pesquisa/analytics

- **Data:** 2026-12-15.
- **Estado:** aprovada pelo fundador na reconciliação documental de 15/12/2026, após auditoria que constatou que o fluxo antes canonizado nesta decisão (NotebookLM → BiepBop → vidIQ como importador/publicador) não corresponde ao fluxo real aprovado e executado em 14–15/12/2026. Esta redação substitui integralmente a anterior.
- **Princípio:** a documentação reflete o fluxo verificado, não capacidades presumidas de ferramentas. Nenhuma capacidade de ferramenta entra no procedimento sem teste real comprovado.
- **Unidade editorial:** o vídeo é unidade editorial independente de artigo do site. Artigo é opcional; pauta, pacote/dossiê e fontes verificadas são obrigatórios. Não criar artigo apenas para justificar vídeo, nem vídeo sem dossiê rastreável. D-014 permanece obrigatória (sem abstracts/resumos nem textos integrais de terceiros).
- **Padrão aprovado de produção:** audiocast minimalista com vozes A1 (quentes/lentas), espectro em camadas B4 reativo à narração, fundo preto, "2ex-lab" e título no topo (título longo em duas linhas), 2560×1440, legendas SRT separadas e revisadas, pronúncia "two ex lab" e áudio em torno de -14 LUFS. Vídeos principais sempre abaixo de 15 minutos, sem alongamento artificial. Não alterar identidade visual/presets aprovados sem pedido específico.
- **Short por episódio:** cada episódio gera 1 vídeo principal + 1 Short derivado (1080×1920, legendas incorporadas curtas), com autonomia editorial. O Short direciona ao site 2exlab.github.io e ao vídeo principal quando pertinente.
- **Ferramentas — papéis verificados:** NotebookLM/Gemini Notebook é apoio opcional de roteiro/pesquisa, não produtor canônico. BiepBop é experimental: não é etapa obrigatória nem validada. O vidIQ conectado é ferramenta de pesquisa, SEO, títulos, metadados e analytics.
- **vidIQ como publicador — não comprovado:** a capacidade alegada de upload/publicação pelo vidIQ (referências anteriores a `canPublish`, `vidiq_video_upload`, `vidiq_social_post_draft_create` e `vidiq_social_post_publish`) não foi comprovada em execução real e não é procedimento disponível. Fica registrada apenas como capacidade alegada e pendente de teste controlado futuro, se o fundador quiser, antes de qualquer canonização.
- **Upload e agendamento:** o YouTube Studio é o procedimento de upload e agendamento, verificado em 14–15/12/2026, até outro método ser testado e comprovado. O upload inicial é sempre **Privado** (não adotar "Não listado" como padrão). Publicação pública ou agendamento somente após revisão e autorização explícita do fundador para a versão exata. Retirar do ar significa tornar Privado, nunca excluir. Comentários só com aprovação do fundador.
- **Playlists reais verificadas em 14/12/2026:** Descobertas científicas — https://www.youtube.com/playlist?list=PLEEzynsBjVkg (episódio Autismo e TDAH agendado); Tecnologia que inclui — https://www.youtube.com/playlist?list=PLYcNs-mVkMqU (IA v2 pública); O QUE É? — Glossário 2e & Neurodiversidade — https://www.youtube.com/playlist?list=PLAru4_QDo1j4 (pública, vazia, estreia prevista para jan/2027).
- **Estado verificado do canal (14–15/12/2026):** IA v2 pública (https://youtu.be/oiNVuz0Lrd8), Short da IA público, episódio Autismo e TDAH (https://youtu.be/ACTU9UJq788) e seu Short agendados para 17/12/2026 às 19h (UTC-3). A verificação avançada do YouTube está pendente, sem pressão sobre o fundador, e bloqueia comentário fixado, links clicáveis e vídeo relacionado do Short.
- **Nota factual (17/12/2026):** leitura pública do canal e das playlists confirmou os vídeos de IA e Autismo e TDAH públicos e listados nas respectivas playlists após a estreia agendada; O QUE É? pública e vazia. Shorts sem ID/URL registrados, descrição/linha Pix/duração/legendas e verificação avançada no Studio permanecem não confirmados nesta leitura. Esta nota não altera o procedimento nem o gate de autorização.
- **Descrições:** preservar a D-026 — toda descrição inclui "Apoie voluntariamente o 2ex-lab: https://2exlab.github.io/sobre/#apoie".
- **Precedência:** D-028 é a decisão vigente do fluxo audiovisual e prevalece sobre a D-021 e sobre as partes da D-025 que presumiam upload pelo vidIQ. Preservam-se da D-025 o audiocast minimalista e o limite abaixo de 15 minutos. D-021 e as partes revogadas da D-025 permanecem registradas como histórico, com nota de substituição, sem apagar o registro.
- **Restrições preservadas:** investimento financeiro zero; sem OAuth/API própria, ferramentas pagas, cartão ou trial; revisão humana integral obrigatória; nenhuma publicação/agendamento sem autorização explícita; direitos e privacidade respeitados.
- **Referências:** docs/youtube/README.md, EDITORIAL_RULES.md, WORKFLOW.md, EPISODE_PACKAGE_TEMPLATE.md, VIDEO_LOG_TEMPLATE.md e PLAYLISTS.md (devem permanecer alinhados a esta decisão).
### D-029 — Posicionamento profissional do fundador e perspectiva transversal de sistemas, UX e neurodiversidade

- **Data:** 2026-12-16.
- **Estado:** aprovada pelo fundador para implementação documental; revisão humana concluída e PR #96 integrada à `main` em 16/12/2026 (merge por `2exlab`). O identificador D-029 foi escolhido pelo fundador porque a D-028 já estava reivindicada pela PR #93 (reconciliação audiovisual), também integrada à `main` em 16/12/2026 (nota factual de 17/12/2026).
- **Decisão:** reconhecer o fundador como profissional sênior de Gestão de Sistemas e UX (Gestor de Sistemas e UX Sênior) e utilizar essa experiência real como perspectiva transversal de todo o editorial — **Sistemas, UX e Neurodiversidade** — integrando ciência, tecnologia, UX, design universal, acessibilidade e experiência humana. Pergunta orientadora: "O sistema foi projetado considerando a variabilidade humana ou espera que todas as pessoas se adaptem a ele?"
- **Protocolo metodológico:** distinguir explicitamente evidência científica, análise profissional, experiência vivida e hipótese/proposta, sem misturar as categorias. A experiência familiar é vivência, não qualificação clínica nem evidência populacional; a privacidade da família é preservada e informações pessoais de familiares não viram apresentação pública sem autorização específica.
- **Credenciais:** não inventar anos de experiência, certificações, diplomas, especializações ou títulos acadêmicos; usar somente a descrição profissional documentada.
- **Limites preservados:** limites clínicos integrais (não diagnosticar, avaliar clinicamente, prescrever, tratar, recomendar terapia individualizada, substituir profissionais de saúde ou declarar eficácia clínica sem evidência apropriada) e distinção entre utilidade percebida, usabilidade, acessibilidade, desempenho técnico, impacto funcional e eficácia clínica.
- **Relação com decisões anteriores:** complementa D-008, D-012, D-024 e D-025; não as substitui. Preserva o escopo científico, o fluxo audiovisual e a identidade visual. Não há obrigação de inserir análise tecnológica em todas as pautas.
- **Documento canônico:** `docs/founder-professional-positioning.md`.

### D-030 — Editorial Master do canal YouTube: diretriz estratégica e editorial v1.0

- **Data:** 2026-12-16.
- **Estado:** aprovada com ajustes reconciliados por delegação expressa do fundador ("resolva logo por mim. Atue como meu estrategista também", 2026-12-16) e integrada à `main` pelo PR #97 em 16/12/2026 (merge por `2exlab`). O identificador D-030 foi verificado livre na `main` e em todas as PRs abertas à época; a D-028 (PR #93) e a D-029 (PR #96) também já estão integradas à `main` (nota factual de 17/12/2026). Publicação/agendamento de vídeos continuam sujeitos aos gates próprios.
- **Decisão:** adotar o EDITORIAL MASTER v1.0 como diretriz estratégica e editorial do canal YouTube: laboratório independente multidisciplinar; missão, público e promessa editorial; três linhas permanentes (Descobertas científicas, Tecnologia que inclui, O QUE É?) correspondentes às playlists existentes; padrão intelectual/científico e personalidade editorial; pacote completo por episódio; governança com aprovação do fundador; indicadores avaliados a cada 30 dias; visão de longo prazo sem promessa de monetização.
- **Ajustes reconciliados (decisão delegada):** (1) frequência vigente de 1 vídeo principal por semana (segundas, 19h) + 1 Short derivado; a meta de 2 vídeos/semana é hipótese de crescimento, decidível somente após a avaliação de 30 dias e com estoque mínimo de 4 episódios aprovados, sem comprometer qualidade nem a capacidade de aprovação do fundador; (2) posicionamento do fundador conforme D-029 (Gestor de Sistemas e UX Sênior, perspectiva Sistemas/UX/Neurodiversidade transversal, pergunta da variabilidade humana, quatro categorias, limites clínicos, privacidade familiar genérica); (3) identidade audiovisual vigente é o padrão validado (audiocast minimalista, fundo preto, vozes A1 + espectro B4 reativo, textos no topo, 2560×1440, abaixo de 15 minutos, SRT separada revisada, pronúncia "two ex lab"); paleta azul-marinho/petróleo/âmbar e imagem-mestra são apenas referência institucional futura; (4) apoio pela linha Pix na descrição (D-026), não por QR Code incorporado em texto; (5) Short sempre com chamado ao site e ao vídeo longo; após aprovação do episódio, upload Privado no YouTube Studio e agendamento conforme a agenda sem nova pergunta (regra permanente de 16/12/2026), publicação só na data agendada/autorizada; vidIQ somente para pesquisa, SEO, metadados e analytics, sem presumir upload/publicação; nenhum crédito de ferramenta ou serviço sem autorização específica do fundador; investimento zero (D-001).
- **Relação com decisões anteriores:** complementa D-008, D-012, D-024, D-025, D-026 e D-029; não as substitui nem altera a PR #93/D-028.
- **Documento canônico:** `docs/youtube/EDITORIAL_MASTER.md`.

### D-031 — Arquitetura research-first: motor de pesquisa, blog e distribuição audiovisual

- **Data:** 2026-12-16.
- **Estado:** diretriz estratégica definitiva aprovada pelo fundador e integrada à `main` pelo PR #98 em 16/12/2026 (merge por `2exlab`). Publicação de artigos/vídeos, alteração de agendamentos, serviços pagos e uso de créditos não estão autorizados por esta decisão; o primeiro ciclo real de coleta v4 rodou em 18/12/2026 (654 registros, 479 sem `provenance` antes da correção da PR #107); regeneração/auditoria da fila permanece pendente e a fotografia antiga não alimenta síntese (nota factual de 18/12/2026, sem alterar a decisão). O identificador D-031 foi verificado livre na `main` (3ea49d9) e nas PRs abertas em 16/12/2026 (nota factual de 17/12/2026).
- **Decisão:** o 2ex-lab adota arquitetura research-first. Hierarquia: (1) Research Engine identifica pesquisas, descobertas, tendências, lacunas e oportunidades; (2) dossiês científicos e técnicos organizam, verificam e contextualizam; (3) blog é a biblioteca central e principal repositório público; (4) YouTube é distribuição audiovisual de investigações selecionadas; (5) outros canais são complementares, sem esteiras próprias. O YouTube não determina o que se pesquisa, seu calendário não limita o blog, artigo não é requisito para vídeo e vídeo não é requisito para artigo: a pauta nasce da investigação.
- **Domínios de pesquisa:** o cadastro único `config/research-topics.json` (versão 4) passa a quatro domínios — A ciência/inteligência/neurodiversidade (18 temas anteriores preservados integralmente), B UX/HCI/experiência, C gestão/engenharia/arquitetura de sistemas, D acessibilidade/design universal — mais tópicos explícitos de interseção entre domínios. Sem segundo motor, sem cadastro paralelo e sem substituir os adaptadores existentes.
- **Fontes:** OpenAlex primário multidisciplinar; Crossref para enriquecimento/reconciliação por DOI; PubMed e Europe PMC como complementos biomédicos restritos a tópicos que tocam o domínio A (principal ou secundário, ex.: interseções UX+autismo). Referenciais oficiais (W3C/WAI, ISO, CAST, NIST) são registrados como referências normativas/técnicas separadas da literatura e nunca apresentados como evidência empírica de eficácia. Sem APIs pagas, assinaturas ou créditos.
- **Classificação:** cada registro expõe área principal, áreas secundárias, interseções identificáveis, proveniência, acesso, licença somente quando verificada e sinalização de retratação quando disponível. Priorização editorial humana pelos critérios do documento canônico; citações e popularidade não são critérios isolados.
- **Relação com decisões anteriores:** complementa D-029 e D-030, sem reescrever ou revogar decisões anteriores; preserva D-001 (investimento zero), D-002 (revisão humana), D-014 (não copiar abstracts/textos de terceiros) e a frequência e o padrão audiovisual da D-030.
- **Documento canônico:** `docs/research-engine.md`.

### D-032 — Resumo em linguagem simples como padrão das postagens do blog

- **Data:** 2026-12-18.
- **Estado:** aprovada pelo fundador em 18/12/2026, após piloto (PR #111) e expansão às 18 postagens publicadas (PR #112), ambas integradas e deployadas no mesmo dia. O identificador D-032 foi verificado livre na `main` (5346735) e nas PRs abertas em 18/12/2026.
- **Decisão:** toda postagem publicada do blog inclui o botão expansível "Resumo em linguagem simples", com resumo pré-gerado com apoio de IA a partir do texto integral da própria postagem e revisado/aprovado pelo fundador antes da publicação. Não há IA ao vivo no clique, API paga, créditos ou JavaScript adicional: o resumo é conteúdo estático no frontmatter (`resumoSimples`), renderizado com `details`/`summary` nativos.
- **Formato:** 3 a 5 pontos em PT-BR simples (padrão: 5), números sempre com contexto/denominador, e campo `limites` exibido como "O que este resumo não diz" (desenho do estudo, país/amostra, o que não foi demonstrado; em tema clínico, fechar com "Este resumo não substitui avaliação profissional."). Rodapé fixo: "Resumo assistido por IA, com revisão editorial."
- **Garantia técnica:** o schema de conteúdo exige `resumoSimples` para `editorialStatus: approved` ou `published`; sem o resumo, a postagem não passa na validação.
- **Limites preservados:** investimento zero (D-001), revisão humana antes de publicar (D-002), nenhum diagnóstico ou recomendação clínica individual, nenhuma afirmação além do texto da postagem.
- **Documento canônico:** `docs/content-authoring.md`.

### D-033 — Áudio da postagem como padrão do blog

- **Data:** 2026-12-18.
- **Estado:** aprovada pelo fundador em 18/12/2026, após piloto na postagem "Autismo e TDAH podem coexistir?" (PR #114, integrada e deployada no mesmo dia) e expansão às demais 17 postagens publicadas. O identificador D-033 foi verificado livre na `main` e na busca de código do repositório em 18/12/2026.
- **Decisão:** toda postagem publicada do blog inclui o player "Ouvir esta postagem", com a postagem inteira narrada em voz sintética feminina natural em PT-BR, pré-gerada na produção e aprovada pelo fundador antes da publicação. Não há síntese ao vivo no clique, API paga ou créditos: o áudio é um MP3 estático hospedado fora do repositório (assets de pre-releases do GitHub), referenciado no frontmatter (`audio.url` + `audio.duracao`) e tocado com o player nativo do navegador, sem JavaScript adicional e sem download antes do play (`preload="none"`).
- **Formato:** ritmo acolhedor na velocidade 97 (a mesma adotada nas vozes do audiocast do canal), nome pronunciado "two ex lab", texto adaptado para escuta sem resumir nem omitir conclusões e limites: títulos de seção falados, números e siglas escritos como devem soar, links internos viram menção ao título, tabelas viram frases corridas, referências remetidas ao texto da postagem e nota editorial mantida no fim. Rótulo fixo: "voz sintética com revisão editorial".
- **Garantia técnica:** o schema de conteúdo exige `audio` para `editorialStatus: approved` ou `published`; sem o áudio, a postagem não passa na validação.
- **Limites preservados:** investimento zero (D-001), revisão humana antes de publicar (D-002), nenhum diagnóstico ou recomendação clínica individual, nenhuma afirmação além do texto da postagem.
- **Documento canônico:** `docs/content-authoring.md`.
