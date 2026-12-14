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

### D-011 — Esteira científica integrada ao NotebookLM
- **Estado:** aprovada pelo fundador em 2026-12-03; Fases A–D implementadas e integradas à main pelo PR #50 em 2026-12-04; Fase E (validação operacional com pauta real e revisão humana) permanece pendente.
- **Decisão:** conectar o fluxo de descoberta e curadoria científica do 2ex-lab à preparação de conteúdo para NotebookLM por meio de uma esteira automatizada. A esteira descobre literatura em Crossref, OpenAlex, PubMed e Europe PMC; seleciona e deduplica resultados; verifica metadados, fontes e acesso/licença; gera dossiês científicos rastreáveis; e prepara um pacote Markdown compartilhado por artigo e vídeo, com brief editorial, fontes, referências, limitações, estruturas narrativas, roteiro e direção visual. O pacote contém somente metadados, links e informações de licença verificadas; não copia abstracts/resumos nem textos integrais de terceiros, conforme D-014.
- **Entrega ao NotebookLM:** disponibilizar um pacote por episódio em uma única página/link Markdown ou HTML para reduzir a inclusão a uma única ação manual quando a conta pessoal não oferecer API oficial adequada. Não presumir sincronização automática do site nem exigir que o fundador copie e organize fontes individualmente.
- **Integração (regra histórica geral):** somente API oficial, gratuita e autorizada poderia automatizar a inclusão direta no NotebookLM. A aplicação audiovisual dessa possibilidade foi posteriormente restringida pela D-021: no fluxo vigente, não configurar OAuth, sincronização por API ou automação de ingestão.
- **Prioridade técnica:** Fases A–D implementadas e integradas. A próxima etapa é a Fase E: executar descoberta real, realizar seleção humana, gerar um pacote real e conferir uma amostra; não ampliar a automação antes de validar qualidade e esforço operacional.
- **Limites:** NotebookLM é ferramenta de produção, não fonte de autoridade científica. Checagem das fontes, revisão humana de cada formato e autorização explícita antes de publicar continuam obrigatórias. Investimento financeiro permanece R$ 0.
- **Referências:** `docs/editorial-multiformat-pipeline.md`, `docs/audiovisual-editorial.md` e tarefas P0 em `TASKS.md`.

### D-025 — Vídeo independente de artigo e publicação aprovada via vidIQ

- **Data:** 2026-12-13.
- **Estado:** aprovada expressamente pelo fundador nesta conversa; implementação documental e ajuste do gerador propostos em PR isolado. Não equivale à autorização de publicação de qualquer vídeo específico.
- **Decisão editorial:** cada vídeo do 2ex-lab é uma unidade editorial própria. A existência de artigo publicado no site não é requisito. A rastreabilidade obrigatória é com uma pauta, pacote editorial/dossiê de evidências, afirmações verificáveis e fontes originais. Quando existir artigo diretamente relacionado, ele pode ser vinculado; quando não existir, não criar associação artificial nem interromper o vídeo.
- **Fluxo de produção vigente:** (1) esteira editorial prepara pauta, pergunta, público, promessa, dossiê, fontes verificadas, roteiro/narração, limitações, direção visual, acessibilidade e metadados; (2) NotebookLM gera áudio/narração; (3) BiepBop transforma o áudio em MP4; (4) fundador assiste/ouve integralmente e revisa conteúdo, áudio, imagem, ritmo, legendas, direitos e acessibilidade; (5) após aprovação do vídeo, o agente importa o MP4 no vidIQ e prepara um rascunho YouTube com título, descrição, tags e privacidade explícitos; (6) a versão exata (vídeo, canal, título, descrição, tags, thumbnail se houver e visibilidade) é apresentada no chat; (7) somente a aprovação explícita dessa versão pelo fundador autoriza a publicação/agendamento via vidIQ.
- **Fontes do NotebookLM:** usar somente artigos já publicados no domínio do 2ex-lab e o pacote autoral do episódio. DOI e links externos citados nesses artigos permanecem como referências para verificação humana, não como fontes de importação direta. Não enviar conteúdo de terceiros em desacordo com D-014.
- **Papel do vidIQ:** além de apoiar SEO/GEO, pode importar o arquivo, preparar o rascunho e publicar no canal YouTube conectado. Usar `vidiq_social_post_draft_create` para criar a versão revisável e `vidiq_social_post_publish` somente após aprovação explícita no chat. A aprovação do conteúdo audiovisual não substitui a aprovação dos metadados, configurações e visibilidade exatos.
- **Conta autorizada:** em 2026-12-13, a conta `@2exlab` apareceu conectada ao vidIQ com `canPublish=true`; revalidar apenas se uma operação indicar perda de autorização.
- **Custo:** preservar R$ 0. Importação do arquivo, criação de rascunho e publicação YouTube pelo fluxo conectado foram identificadas como operações sem créditos vidIQ. Não usar ações de atualização de vídeos já existentes que consumam créditos sem autorização específica; não ativar plano pago, billing ou cartão.
- **Privacidade/publicação:** todo vídeo novo deve ser preparado e publicado inicialmente como **Não listado (`unlisted`)**, regra padrão permanente do canal. Não usar `public` nem `private` por inferência. Uma mudança para `public` exige autorização explícita posterior do fundador para aquela versão; `private` só deve ser usado quando solicitado expressamente. A visibilidade deve constar no rascunho e na aprovação final.
- **Vídeos longos:** para vídeos acima de 15 minutos, verificar a elegibilidade/verificação do canal no YouTube. Se a plataforma recusar, interromper e orientar a verificação; não cortar ou alterar o conteúdo apenas para contornar o requisito.
- **Minimalismo visual:** adotar o minimalismo deliberado como linguagem preferencial. O conteúdo é protagonista; áreas negativas são intencionais; elementos visuais só entram quando acrescentam compreensão. Não tratar ausência de imagens/infográficos como falha automática. Waveform é recurso opcional, não assinatura obrigatória.
- **Integridade:** D-014, revisão humana, direitos autorais, privacidade, acessibilidade e limites clínicos permanecem vigentes. Nenhuma recomendação de SEO pode alterar conclusões, ressalvas, promessa ou escopo científico.
- **Relação com decisões anteriores:** esta decisão substitui a exigência de artigo da seção 11/D-015 e substitui as etapas de upload manual pelo YouTube Studio e de vidIQ apenas como ferramenta pós-upload previstas na D-021. Mantém D-010, D-011, D-013 e D-014, naquilo que não conflitar com a D-025.
- **Referências:** `docs/audiovisual-editorial.md`, seção 11.10 de `docs/editorial-multiformat-pipeline.md`, `scripts/build_editorial_package.py` e tarefas P0 em `TASKS.md`.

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


### D-021 — Fluxo audiovisual: Gemini Notebook, avaliação privada e otimização vidIQ
- **Data:** 2026-12-06.
- **Estado:** aprovado expressamente em 2026-12-06; a etapa de upload/otimização/publicação foi substituída pela D-025 em 2026-12-13. Preservar este registro como histórico.
- **Decisão:** a esteira editorial científica do 2ex-lab prepara o pacote completo do episódio; o Gemini Notebook/NotebookLM gera o vídeo a partir desse pacote. O formato não fica restrito a Shorts: vídeos principais e documentários mais longos são permitidos e devem ter duração adequada à pergunta, à evidência e à narrativa.
- **Direção de arte:** preservar a direção de arte já aprovada e registrada nos guias e no pacote de cada episódio. O Gemini Notebook não deve impor automaticamente uma estética própria nem alterar paleta, tipografia, composição, tom, continuidade visual ou critérios de acessibilidade.
- **Sequência operacional:** (1) esteira editorial prepara pesquisa, dossiê, roteiro, fontes permitidas, direção visual e orientações de metadados; (2) fundador gera o vídeo no Gemini Notebook; (3) vídeo é enviado manualmente pelo YouTube Studio com visibilidade **Privado**, sem agendamento, para avaliação; (4) após a avaliação humana inicial, vidIQ apoia a otimização de título, descrição, tags, palavras-chave e demais metadados disponíveis, além da inclusão de links para fontes, artigo de origem e links de afiliados quando forem genuinamente pertinentes; (5) metadados e links passam por conferência final; (6) somente autorização explícita do fundador permite tornar público ou agendar.
- **Papel do vidIQ (histórico):** na decisão original, era ferramenta de otimização posterior ao envio privado; essa limitação foi substituída pela D-025, que autoriza upload, rascunho e publicação via vidIQ após aprovação explícita da versão final.
- **Afiliados:** links somente quando houver relação real com o tema e utilidade para a audiência; nunca influenciam pauta, conclusão ou recomendação científica. Identificar claramente a natureza comercial/afiliada conforme as regras aplicáveis. Não inserir links por obrigação ou quando não houver pertinência.
- **Restrições:** investimento financeiro zero; usar somente recursos gratuitos já disponíveis; sem OAuth, sincronização por API, automação de upload, Vercel ou novas integrações nesta sequência. Preservar D-014: não copiar abstracts nem textos integrais protegidos para o pacote ou para ferramentas externas; usar metadados, links e licenças verificadas.
- **Revisão:** a avaliação privada não equivale à autorização de publicação. Revisar conteúdo, narração, imagens, legendas, acessibilidade, metadados, links e disclosures antes de pedir autorização final.
- **Referências históricas:** docs/editorial-multiformat-pipeline.md seção 11.9 (registro histórico); docs/audiovisual-editorial.md; tarefas P0 em TASKS.md.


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
- **Distribuição:** priorizar busca orgânica, sitemap, RSS, compartilhamento direto e canais efetivamente ativos. Não inventar perfis, audiência ou métricas. Seguir D-025 para audiovisual.
- **Participação:** começar por e-mail (mailto) e RSS. Não implantar comentários, cadastro, formulários públicos ou upload nesta fase. Não solicitar laudos, prontuários, dados de crianças ou informações sensíveis de saúde. Relatos não substituem evidência e não serão publicados de forma identificável sem autorização específica.
- **Recursos e monetização:** biblioteca reúne funções de acessibilidade documentadas oficialmente, sem comissão, e recomendações ligadas a artigos publicados e avaliadas editorialmente. Links afiliados exigem disclosure claro, finalidade, público, limitações, acessibilidade, privacidade, custo, alternativas e data de verificação. Não aceitar inserções pagas.
- **Produtos e serviços próprios:** guias e produtos digitais dependem de validação de demanda; serviços dependem de escopo, qualificação, preço e condições claramente definidos antes de oferta pública. Não fazer promessas clínicas.
- **Referências:** docs/distribution-measurement.md, docs/reader-privacy-and-participation.md e docs/monetization.md.
