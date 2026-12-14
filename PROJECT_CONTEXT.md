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


## Produção audiovisual — fluxo vigente (D-025, 2026-12-13)

A produção audiovisual é uma frente editorial própria e não depende de artigo publicado no site. Cada vídeo exige pauta, pergunta central, público, promessa honesta, dossiê/pacote rastreável, fontes verificadas, roteiro/narração e revisão humana. O artigo é opcional e só é associado quando existir e tiver relação direta.

**Fluxo operacional:** pacote editorial e evidências → NotebookLM para áudio/narração → BiepBop para transformar a narração em MP4 → revisão integral do vídeo pelo fundador → vidIQ prepara o rascunho de YouTube com título, descrição, tags e visibilidade padrão **Não listado (`unlisted`)** → apresentação da versão exata no chat → publicação pelo vidIQ somente após aprovação explícita dessa versão. Não listado é a regra permanente para todo vídeo novo; Público exige autorização explícita posterior para a versão exata, e Privado só deve ser usado quando solicitado expressamente. O canal `@2exlab` está conectado ao vidIQ e `canPublish=true` foi confirmado em 2026-12-13. Upload, criação de rascunho e publicação YouTube estão disponíveis sem créditos vidIQ; ações de atualização de vídeos já existentes podem consumir créditos e não devem ser usadas sem autorização específica.

O minimalismo editorial é a linguagem preferencial: conteúdo protagonista, poucos elementos intencionais, áreas negativas, ritmo confortável e acessibilidade. A ausência de imagens/infográficos não é falha automática; cada elemento deve contribuir para compreensão. Waveform é opcional. Vídeos longos são permitidos quando a pauta exigir; acima de 15 minutos, verificar elegibilidade do canal no YouTube.

A D-014 permanece integralmente vigente: metadados, links e licenças verificadas; sem copiar abstracts/resumos ou textos integrais de terceiros. Revisão humana e autorização explícita da versão final de publicação são obrigatórias. Norma detalhada: [docs/audiovisual-editorial.md](docs/audiovisual-editorial.md) e seção 11.10 de [docs/editorial-multiformat-pipeline.md](docs/editorial-multiformat-pipeline.md).

## Esteira científica compartilhada — D-011; fluxo audiovisual específico — D-025

A esteira de descoberta e normalização (OpenAlex, Crossref, PubMed e Europe PMC), seleção editorial, dossiês e geração de pacote Markdown compartilhado para artigos e vídeos está integrada à `main` pelas Fases A–D (PRs #46, #49 e #50). O mesmo dossiê pode alimentar mais de um formato, mas não exige que um artigo seja produzido ou publicado para que o vídeo exista.

O pacote contém somente metadados bibliográficos, identificadores, links, proveniência e informações de acesso/licença quando verificadas. Não inclui abstracts/resumos nem textos integrais de terceiros (D-014). A leitura das publicações originais e a síntese autoral continuam obrigatórias e humanas.

A documentação e o sincronizador local da API oficial Gemini Notebook (PR #60) permanecem como histórico técnico; OAuth, sincronização por API e ingestão automatizada não fazem parte do fluxo atual. Para NotebookLM, usar somente artigos já publicados no domínio do 2ex-lab e o pacote autoral do episódio; DOI e links externos citados nesses artigos são referências para verificação humana, não fontes para importação direta.

**Fluxo operacional vigente — D-025 (2026-12-13):** pacote editorial → NotebookLM para áudio/narração → BiepBop para MP4 → revisão humana integral → vidIQ para rascunho em Não listado (`unlisted`) e publicação no YouTube após aprovação explícita no chat. Não listado é o padrão permanente; Público exige autorização explícita posterior e Privado só é usado quando solicitado. Artigo relacionado é opcional. Não usar ferramentas pagas nem consumir créditos em ações de metadados sem autorização.

## Princípio editorial permanente — paralelo ciência e tecnologia (D-012)

Em todo o 2ex-lab, estabelecer um paralelo entre ciência e tecnologia sempre que for pertinente à pauta e às necessidades das pessoas — sem forçar conexões artificiais. A ciência e as evidências sustentam as afirmações; UX, acessibilidade, tecnologias assistivas, ferramentas digitais e IA entram como possibilidades de aplicação e suporte. Recomendações devem ser contextuais, discretas e não invasivas, com limites, riscos, privacidade, custos e alternativas não digitais explicitados. Não presumir benefício universal nem atribuir eficácia clínica sem evidência apropriada.

A experiência profissional do fundador em UX, gestão de sistemas e tecnologia pode ser apresentada como perspectiva profissional aplicada, claramente separada de evidência científica e de autoridade clínica. Não inventar credenciais nem falar em nome das pessoas neurodivergentes; a experiência humana deve orientar as perguntas e a avaliação.

## Direção de arte audiovisual — baseline confirmado (2026-12-03)

A identidade visual dos vídeos deve manter continuidade a partir da imagem-mestra enviada pelo fundador: estética editorial científica moderna, minimalista e sofisticada; paleta azul-marinho profundo, azul-petróleo e âmbar; tipografia limpa; composição arejada; infográficos verificáveis; tom acolhedor e adulto. A gramática exata de contornos, formas, textura, proporções e códigos HEX depende da inspeção do arquivo original e não deve ser inventada. Norma: seção 13 de docs/audiovisual-editorial.md.

## Distribuição, mensuração e participação (D-023 — 2026-12-11)

A estratégia vigente prioriza descoberta orgânica, RSS e canais editoriais ativos. A inspeção inicial do Search Console retornou zero cliques/impressões nos últimos 28 dias e status “URL is unknown to Google” para a homepage, páginas centrais, sitemap, robots, RSS e seis artigos recentes. Isso não prova ausência absoluta de visitantes; indica que a descoberta orgânica ainda não é mensurável na propriedade consultada.

A propriedade GA4 existe (G-GG6S038SX0), mas sua tag não está instalada no site publicado; PR #31 permanece draft. Não ativar rastreamento sem avaliação específica de privacidade e consentimento. Usar Search Console, YouTube Studio e GitHub Traffic como fontes agregadas.

O canal YouTube @2exlab foi consultado pelo vidIQ em 13/12/2026: 0 inscritos, 0 visualizações acumuladas e 1 vídeo público informado no perfil do canal. A conta está conectada ao vidIQ e apta a publicar (`canPublish=true`). O RSS, sitemap e robots já existem. A biblioteca de recursos, página de participação e nota de privacidade foram integradas à `main` pelo PR #76 em 11/12/2026; o build da branch principal passou, mas o deploy manual ainda não foi executado. Participação inicial é por e-mail e RSS, sem comentários ou formulários públicos.

Normas: docs/distribution-measurement.md, docs/reader-privacy-and-participation.md, docs/monetization.md e D-023 em DECISIONS.md.
A biblioteca /recursos/ também reúne uma seleção inicial, sem comissão, de recursos de acessibilidade documentados oficialmente: Reading mode no Android, recursos de acessibilidade do Windows 11 e Falar Conteúdo da Tela/Seleção no iPhone. Requisitos, limitações e lacunas de privacidade estão registrados em docs/resource-evaluation.md; não há alegação de testes práticos ou eficácia clínica.
