# PROJECT_CONTEXT — 2ex-lab

**Objetivo:** oferecer a agentes e colaboradores um resumo operacional verificável do projeto, sem depender exclusivamente do histórico de conversas.

## Identificação

- Nome: 2ex-lab.
- Repositório: [2exlab/2exlab.github.io](https://github.com/2exlab/2exlab.github.io).
- Branch principal verificada na criação desta documentação: `main`.
- Site público informado pelo projeto: https://2exlab.github.io/
- Idioma editorial principal: português brasileiro, com alcance e referências internacionais.
- Missão: investigar e comunicar a interseção entre ciência, tecnologia, saúde, acessibilidade e experiência humana, com foco em dupla excepcionalidade (2e), altas habilidades/superdotação e demais neurodivergências.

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
- Intenção de substituir o Buy Me a Coffee por apoio via QR Code Pix.

Esses pontos são registros históricos de decisões/intenção, não prova do estado atual do código. Verifique o repositório antes de implementar, reintroduzir ou remover qualquer funcionalidade.

## Regra de atualização

Atualize este arquivo somente quando houver mudança duradoura no objetivo, arquitetura, restrições ou contexto operacional. Registre decisões com data em DECISIONS.md e progresso em TASKS.md/CHANGELOG.md.


## Produção audiovisual — diretriz vigente (2026-12-03)

A produção audiovisual é uma frente editorial própria, submetida ao rigor científico e aos pilares D-008. Cada peça parte de pergunta central, público definido, promessa editorial honesta e dossiê de evidências; deve acrescentar valor narrativo e visual, sem ser mera leitura de artigo ou reação a tendências. Formato e duração são escolhidos caso a caso. A identidade deve ser moderna, minimalista e sofisticada, com infográficos verificáveis e acessibilidade planejada desde o roteiro. NotebookLM/Video Overview é opção de apoio, não padrão obrigatório nem fonte de autoridade. Primeiro validar um episódio principal; Shorts são derivados apenas quando autônomos; podcast/Spotify fica para etapa posterior. Toda peça exige revisão humana própria e autorização explícita antes de publicar/agendar. Investimento financeiro permanece zero. Norma detalhada: [docs/audiovisual-editorial.md](docs/audiovisual-editorial.md).


## Esteira científica compartilhada — D-011; fluxo audiovisual específico — D-021

A esteira de descoberta e normalização (OpenAlex, Crossref, PubMed e Europe PMC), seleção editorial, dossiês e geração de pacote Markdown compartilhado para artigos e vídeos está integrada à `main` pelas Fases A–D (PRs #46, #49 e #50). Os adaptadores PubMed e Europe PMC foram validados em smoke test real e habilitados na configuração; a descoberta agendada seguinte deve confirmar seu comportamento conjunto em uma execução completa.

O pacote contém somente metadados bibliográficos, identificadores, links, proveniência e informações de acesso/licença quando verificadas. Não inclui abstracts/resumos nem textos integrais de terceiros (D-014). A leitura das publicações originais e a síntese autoral continuam obrigatórias e humanas.

A documentação e o sincronizador local da API oficial Gemini Notebook (PR #60) permanecem no repositório como histórico técnico, mas **OAuth, sincronização por API e ingestão automatizada não fazem parte do fluxo audiovisual vigente**. Não configurar nem executar essa integração sem nova decisão expressa do fundador.

**Fluxo operacional vigente — D-021 (2026-12-06):** a esteira editorial prepara o pacote completo; o fundador gera o vídeo diretamente no Gemini Notebook, inclusive vídeos longos/documentários quando a pauta exigir; a direção de arte aprovada pelo 2ex-lab deve ser preservada; o upload é manual pelo YouTube Studio com visibilidade **Privado**, sem agendamento; após a avaliação humana inicial, vidIQ é usado para otimizar título, descrição, tags, palavras-chave e metadados, sempre subordinado ao pacote editorial e às fontes. O vídeo permanece privado até autorização explícita para publicação ou agendamento. vidIQ não gera nem envia o vídeo.

Não há upload automatizado, Vercel ou nova integração neste fluxo. Investimento financeiro permanece zero e D-014 continua proibindo copiar abstracts/resumos e textos integrais de terceiros. Nenhum vídeo é publicado sem revisão humana e autorização explícita.

## Princípio editorial permanente — paralelo ciência e tecnologia (D-012)

Em todo o 2ex-lab, estabelecer um paralelo entre ciência e tecnologia sempre que for pertinente à pauta e às necessidades das pessoas — sem forçar conexões artificiais. A ciência e as evidências sustentam as afirmações; UX, acessibilidade, tecnologias assistivas, ferramentas digitais e IA entram como possibilidades de aplicação e suporte. Recomendações devem ser contextuais, discretas e não invasivas, com limites, riscos, privacidade, custos e alternativas não digitais explicitados. Não presumir benefício universal nem atribuir eficácia clínica sem evidência apropriada.

A experiência profissional do fundador em UX, gestão de sistemas e tecnologia pode ser apresentada como perspectiva profissional aplicada, claramente separada de evidência científica e de autoridade clínica. Não inventar credenciais nem falar em nome das pessoas neurodivergentes; a experiência humana deve orientar as perguntas e a avaliação.

## Direção de arte audiovisual — baseline confirmado (2026-12-03)

A identidade visual dos vídeos deve manter continuidade a partir da imagem-mestra enviada pelo fundador: estética editorial científica moderna, minimalista e sofisticada; paleta azul-marinho profundo, azul-petróleo e âmbar; tipografia limpa; composição arejada; infográficos verificáveis; tom acolhedor e adulto. A gramática exata de contornos, formas, textura, proporções e códigos HEX depende da inspeção do arquivo original e não deve ser inventada. Norma: seção 13 de docs/audiovisual-editorial.md.

## Distribuição, mensuração e participação (D-023 — 2026-12-11)

A estratégia vigente prioriza descoberta orgânica, RSS e canais editoriais ativos. A inspeção inicial do Search Console retornou zero cliques/impressões nos últimos 28 dias e status “URL is unknown to Google” para a homepage, páginas centrais, sitemap, robots, RSS e seis artigos recentes. Isso não prova ausência absoluta de visitantes; indica que a descoberta orgânica ainda não é mensurável na propriedade consultada.

A propriedade GA4 existe (G-GG6S038SX0), mas sua tag não está instalada no site publicado; PR #31 permanece draft. Não ativar rastreamento sem avaliação específica de privacidade e consentimento. Usar Search Console, YouTube Studio e GitHub Traffic como fontes agregadas.

O canal YouTube @2exlab foi identificado pelo vidIQ com zero inscritos, zero visualizações acumuladas e zero vídeos na consulta de 11/12/2026. O RSS, sitemap e robots já existem. A biblioteca de recursos, página de participação e nota de privacidade foram integradas à `main` pelo PR #76 em 11/12/2026; o build da branch principal passou, mas o deploy manual ainda não foi executado. Participação inicial é por e-mail e RSS, sem comentários ou formulários públicos.

Normas: docs/distribution-measurement.md, docs/reader-privacy-and-participation.md, docs/monetization.md e D-023 em DECISIONS.md.
A biblioteca /recursos/ também reúne uma seleção inicial, sem comissão, de recursos de acessibilidade documentados oficialmente: Reading mode no Android, recursos de acessibilidade do Windows 11 e Falar Conteúdo da Tela/Seleção no iPhone. Requisitos, limitações e lacunas de privacidade estão registrados em docs/resource-evaluation.md; não há alegação de testes práticos ou eficácia clínica.


## YouTube — regra operacional vigente (D-025, 2026-12-14)

- Pasta canônica exclusiva: docs/youtube/ (README, regras editoriais/visuais, fluxo, modelo de pacote e registro por vídeo).
- Formato visual: audiocast minimalista, com o áudio como protagonista e os vídeos recentes avaliados pelo fundador como referência. Evitar excesso de animação, B-roll, slides e infográficos sem justificativa editorial.
- Duração dos vídeos principais: sempre inferior a 15 minutos, com margem de segurança.
- Fluxo: pacote científico/editorial → Gemini Notebook/NotebookLM → aprovação humana do arquivo → vidIQ para metadados/tags e upload ao YouTube em modo Privado → conferência do upload/metadados → autorização explícita para publicar ou agendar.
- A aprovação do vídeo autoriza avançar para preparação/upload privado; não autoriza publicação pública.
- docs/youtube/ prevalece sobre instruções antigas conflitantes de upload manual pelo YouTube Studio. Investimento zero e revisão humana permanecem obrigatórios.

## Posicionamento profissional do fundador — Sistemas, UX e Neurodiversidade (D-029, 2026-12-16)

O fundador é Gestor de Sistemas e UX Sênior, com trajetória em tecnologia, experiência do usuário e arquitetura de soluções. Essa experiência é a perspectiva transversal do editorial, nas dimensões ciência e neurodiversidade; UX, sistemas e design universal; tecnologia que inclui; e experiência humana e sistemas — sem substituir os pilares D-008/D-012 nem obrigar análise tecnológica em todas as pautas. Protocolo: distinguir evidência científica, análise profissional, experiência vivida e hipótese/proposta. A experiência vivida no contexto da neurodiversidade familiar pode orientar perguntas, não é qualificação clínica nem evidência populacional, e informações pessoais e de saúde de familiares permanecem privadas, salvo autorização específica para cada uso. Não inventar anos de experiência ou credenciais. Documento canônico: `docs/founder-professional-positioning.md`.
