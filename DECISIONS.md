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

### D-006 — Apoio via Pix em avaliação
- **Decisão histórica/intenção:** avaliar QR Code Pix como substituto do Buy Me a Coffee.
- **Condição:** confirmar artefato, implementação, exibição em dispositivos móveis e aprovação antes de publicar.
- **Verificação:** não assumir que a integração está concluída.

### D-007 — Documentação operacional para agentes
- **Decisão:** manter um protocolo mestre e arquivos de contexto, decisões, tarefas e alterações no repositório.
- **Justificativa:** facilitar continuidade entre sessões e ferramentas, reduzir repetição e preservar decisões.
- **Implementação inicial:** branch `chore/agent-operating-system`; integrar à branch principal somente após revisão/validação.

### D-008 — Ciência, tecnologia e neurodiversidade: posicionamento editorial ampliado
- **Estado:** aprovada pelo fundador e integrada à `main` em 2026-12-03 pelo PR #34 (squash commit `896ebdcc800c0245274510f23d5e6104d01c04f3`). Build do PR #34 e build/deploy da `main` concluíram com sucesso.
- **Decisão:** posicionar o 2ex-lab na interseção entre ciência, tecnologia, saúde, acessibilidade e experiência humana, mantendo 2e e demais neurodivergências como foco temático.
- **Fundamento:** a ciência e a qualidade das evidências continuam sendo a base de toda afirmação; tecnologia, UX, acessibilidade e interação humano-computador são frentes de investigação e aplicação, não apenas temas periféricos.
- **Frentes:** pesquisa científica; UX e design inclusivo; tecnologias assistivas e ferramentas digitais; IA aplicada de forma contextual; investigação de usabilidade, acessibilidade, privacidade, segurança, custo, eficácia técnica e impacto funcional.
- **Limites:** o projeto não diagnostica, avalia clinicamente indivíduos, prescreve ou trata, nem substitui profissionais habilitados. Não afirma eficácia clínica sem evidência apropriada. Deve distinguir utilidade percebida, usabilidade, eficácia técnica, impacto funcional e eficácia clínica.
- **Experiência humana:** relatos e participação de pessoas neurodivergentes ajudam a formular perguntas e avaliar contexto, mas não substituem evidências científicas.
- **Princípio orientador:** “A ciência fundamenta. A tecnologia possibilita. A experiência humana orienta.”
- **Consequência:** atualizar MASTER_PROMPT, AGENTS, PROJECT_CONTEXT e políticas editoriais; não alterar automaticamente categorias, identidade visual, artigos ou páginas públicas nesta etapa.

### D-011 — Esteira científica e pacote editorial compartilhado
- **Estado:** aprovada em 2026-12-03; fases de descoberta, normalização, deduplicação, dossiês e pacote editorial integradas à `main`. A decisão audiovisual anterior foi substituída pela D-024 em 2026-12-11.
- **Decisão:** manter uma esteira científica compartilhada para artigos e audiovisual. Ela consulta Crossref, OpenAlex, PubMed e Europe PMC; normaliza e deduplica registros; verifica metadados, proveniência e acesso/licença; gera dossiês rastreáveis e um pacote Markdown por pauta.
- **Conteúdo do pacote:** pergunta central, público, promessa, fontes bibliográficas, identificadores, links, limitações, afirmações rastreáveis, estrutura narrativa, roteiro autoral, direção visual, acessibilidade e metadados editoriais.
- **Direitos:** o pacote contém somente metadados, links, proveniência e licenças verificadas. Não copiar abstracts/resumos nem textos integrais de terceiros, conforme D-014.
- **Limites:** a esteira prepara materiais, mas não valida conclusões científicas, não substitui leitura das fontes originais e não aprova nem publica conteúdo. Revisão humana continua obrigatória.
- **Referências:** `docs/editorial-multiformat-pipeline.md`, `docs/evidence-dossiers.md` e tarefas P0 em `TASKS.md`.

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
- **Ferramentas:** sistemas automatizados são auxiliares de produção, nunca autoridade científica nem substitutos de checagem/revisão. Manter investimento zero, privacidade e revisão humana.
- **Revisão/publicação:** cada peça (roteiro, áudio, vídeo, Short, thumbnail, descrição e legendas) exige revisão humana apropriada. Nenhuma publicação ou programação sem autorização explícita do fundador.
- **Sequenciamento:** validar um episódio principal antes de escalar Shorts, podcast/Spotify ou novas plataformas. A pauta do primeiro episódio será escolhida após triagem e pesquisa, não presumida a partir de listas históricas.
- **Referência normativa:** `docs/audiovisual-editorial.md` e `docs/editorial-multiformat-pipeline.md`.

### D-012 — Paralelo permanente entre ciência e tecnologia e perspectiva profissional do fundador

- **Data:** 2026-12-03.
- **Estado:** aprovada pelo fundador; registrada nesta branch/PR para revisão humana antes da integração.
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


### D-021 — Fluxo audiovisual anterior: geração externa e avaliação privada
- **Data:** 2026-12-06.
- **Estado:** substituída pela D-024 em 2026-12-11; não utilizar como procedimento operacional.
- **Registro histórico:** a sequência anterior previa preparar o pacote editorial, gerar o vídeo em uma plataforma externa, transferir manualmente para avaliação privada, revisar o conteúdo e otimizar metadados antes de eventual publicação.
- **Regras preservadas:** investimento financeiro zero, direção de arte aprovada, D-014, revisão humana individual e autorização explícita do fundador antes de tornar qualquer vídeo público ou agendar.
- **Motivo da substituição:** reduzir etapas manuais, manter a composição visual sob controle do projeto e gerar o artefato diretamente a partir do pacote editorial versionado.

### D-022 — Delegação condicional para preparação e publicação editorial
- **Data:** 2026-12-11.
- **Estado:** autorização operacional expressa pelo fundador em 2026-12-11; revisão humana e autorização individual dos seis artigos foram confirmadas pelo fundador, com integração e deploy concluídos.
- **Decisão:** o fundador autoriza o agente a conduzir, sem interrupções desnecessárias, descoberta, triagem, leitura das fontes, síntese autoral, dossiês, pacotes editoriais, testes automatizados e preparação de PRs; também autoriza a integração e publicação de artigos que cumpram os critérios editoriais e científicos já aprovados.
- **Condição obrigatória:** esta delegação não substitui nem revoga a D-002. Cada artigo continua exigindo verificação das fontes, revisão editorial e aprovação humana real antes de receber status `approved` ou `published`. O campo `humanReviewedBy` só pode identificar uma pessoa que efetivamente revisou e aprovou aquele artigo.
- **Publicação:** após a aprovação humana de cada artigo, o agente pode executar as etapas técnicas de integração e publicação que estiverem disponíveis, respeitando a política de deploy manual. Se a interface de execução do workflow não estiver disponível ao agente, a ação manual mínima do fundador será solicitada.
- **Execução confirmada em 2026-12-11:** seis artigos foram integrados à `main` pelos PRs #68, #71 e #72, com metadados de revisão humana, e o workflow manual de GitHub Pages concluiu com sucesso na execução #48810812433. A verificação HTTP independente das rotas permanece pendente por limitação de DNS no ambiente.
- **Restrições inalteradas:** investimento financeiro zero, D-014 (não copiar abstracts/textos integrais de terceiros), revisão humana obrigatória, sem publicação automática e sem deploy sem autorização/validação.

### D-023 — Distribuição, mensuração e participação de leitores com privacidade desde a concepção

- **Data:** 2026-12-11.
- **Estado:** aprovada pelo fundador; implementação proposta em PR isolado, sem deploy automático.
- **Decisão:** ampliar distribuição e sustentabilidade financeira sem comprometer independência editorial, privacidade, custo zero ou baixa manutenção.
- **Mensuração:** não instalar GA4, pixels, remarketing ou rastreadores comportamentais no site nesta fase. Manter PR #31 em draft até avaliação específica de finalidade, minimização, retenção, consentimento e transparência. Usar Search Console, YouTube Studio e GitHub Traffic como fontes agregadas complementares, sempre com período e limitações.
- **Distribuição:** priorizar busca orgânica, sitemap, RSS, compartilhamento direto e canais efetivamente ativos. Não inventar perfis, audiência ou métricas. Seguir D-024 para audiovisual.
- **Participação:** começar por e-mail (mailto) e RSS. Não implantar comentários, cadastro, formulários públicos ou upload nesta fase. Não solicitar laudos, prontuários, dados de crianças ou informações sensíveis de saúde. Relatos não substituem evidência e não serão publicados de forma identificável sem autorização específica.
- **Recursos e monetização:** biblioteca reúne funções de acessibilidade documentadas oficialmente, sem comissão, e recomendações ligadas a artigos publicados e avaliadas editorialmente. Links afiliados exigem disclosure claro, finalidade, público, limitações, acessibilidade, privacidade, custo, alternativas e data de verificação. Não aceitar inserções pagas.
- **Produtos e serviços próprios:** guias e produtos digitais dependem de validação de demanda; serviços dependem de escopo, qualificação, preço e condições claramente definidos antes de oferta pública. Não fazer promessas clínicas.
- **Referências:** docs/distribution-measurement.md, docs/reader-privacy-and-participation.md e docs/monetization.md.


### D-024 — HyperFrames como motor de renderização audiovisual
- **Data:** 2026-12-11.
- **Estado:** aprovada pelo fundador; CI ponta a ponta do Episódio 01 verde e artifact gerado. Integração à `main` permanece condicionada à revisão humana do MP4 e à revisão do PR.
- **Decisão:** HyperFrames é o motor principal de composição e renderização audiovisual do 2ex-lab. O pacote editorial versionado é a fonte única de roteiro, storyboard, fontes, ressalvas e direção visual. O pipeline gera narração e transcrição localmente, sincroniza legendas e produz MP4 sem exigir cópia manual de conteúdo para outra plataforma.
- **PR anterior:** PR #63 foi encerrada como obsoleta e não integrada; sua branch fica apenas como referência histórica. A implementação vigente é a PR #78.
- **Primeiro alvo:** Episódio 01, master 16:9, 1920×1080, 30 fps, sete cenas e duração editorial prevista de 150–195 segundos, conforme `docs/production-packages/episodio-01-altas-habilidades-aprendizagem-2e.md`.
- **Automação:** o GitHub Actions executa testes offline, renderização e verificações técnicas; disponibiliza MP4, SRT e relatórios como artifact de GitHub Actions com retenção de um dia. O artifact não é preview público do site nem armazenamento permanente; como o repositório é público, não é confidencial.
- **Limites científicos e editoriais:** o renderizador não pesquisa, não valida evidências e não altera roteiro ou conclusões. A revisão humana do roteiro e do vídeo é obrigatória. A paleta semântica segue D-013, mas os valores cromáticos exatos permanecem pendentes de inspeção da imagem-mestra.
- **Distribuição:** nenhum upload, deploy, publicação ou agendamento automático. Qualquer transferência autorizada começa com visibilidade Privado; publicação pública ou agendamento exige autorização explícita posterior do fundador.
- **Restrições:** R$ 0, sem APIs pagas, créditos comerciais, serviços de geração externos ou novos provedores. Preservar D-014 e D-002.
- **Referência técnica:** `docs/hyperframes-episode-renderer.md` e `docs/audiovisual-editorial.md`.


### D-025 — Linha audiovisual de tecnologia e ajuste de cadência da narração
- **Data:** 2026-12-12.
- **Estado:** implementação documental e técnica proposta em PR #78 isolada; revisão humana do MP4 pendente.
- **Decisão:** o canal do YouTube terá duas linhas editoriais distintas e complementares: (1) divulgação científica sobre 2e/neurodivergências; (2) comparativos e avaliações contextuais de tecnologia, acessibilidade e UX. Ambas reutilizam a mesma identidade, renderer HyperFrames, infraestrutura editorial e gate de revisão humana.
- **Linha de tecnologia:** pautas começam por necessidades reais, não por produtos. Comparações devem explicitar método, versões, data, evidências, itens não verificados, privacidade, acessibilidade, custo e adequação por cenário. Não fabricar rankings nem alegar eficácia clínica.
- **Monetização:** comissões nunca determinam pauta, avaliação ou conclusão. Afiliados, quando justificados, ficam no artigo correspondente do site, com disclosure próximo ao link e alternativas sem afiliação. A descrição do YouTube permanece sujeita à D-015 e aponta somente para o artigo interno correspondente.
- **Narração:** manter Kokoro local e a voz feminina pt-BR `pf_dora`; ajustar velocidade padrão de 0,76 para 0,90 para reduzir a lentidão artificial. A naturalidade final não é declarada aprovada antes da revisão humana do vídeo.
- **Restrições:** investimento zero; nenhuma ferramenta, integração, API paga, upload, deploy ou publicação automática. A PR #78 permanece isolada até o gate humano.
- **Referências:** `docs/youtube-technology-accessibility-editorial.md`, `docs/hyperframes-episode-renderer.md` e `docs/audiovisual-editorial.md`.
