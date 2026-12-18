# Plano de saneamento integral — 2ex-lab

**Documento operacional para Muse (executor)**  
**Data-base:** 17/12/2026  
**Repositório:** https://github.com/2exlab/2exlab.github.io  
**Branch-base verificada:** `main` — `ec2726d9436b6bedf4059f1aa39079945b10dd74`  
**Responsável estratégico pela avaliação final:** ChatGPT estrategista do 2ex-lab  
**Objetivo:** eliminar o máximo possível de pendências técnicas, editoriais, científicas, operacionais e de distribuição, com investimento financeiro zero e mínima intervenção do fundador.

> **Status em 18/12/2026:** fotografia do plano na data-base. Parte foi executada e integrada (#105/#102/#107/#108); ver `docs/operational/RELATORIO-EXECUCAO-SANEAMENTO-2026-12-18.md`, TASKS.md e Issue #103 para o estado atual. Caixas desmarcadas abaixo não significam, por si só, que nada foi feito.

---

## 1. Mandato de execução

Muse deve conduzir este plano de ponta a ponta, em sequência, sem solicitar decisões técnicas rotineiras ao fundador. Deve investigar, priorizar, executar, testar, documentar e validar cada tarefa. Deve continuar trabalhando até:

1. concluir todas as tarefas que estejam dentro de sua autonomia e capacidade técnica;
2. preparar, com evidências, todas as mudanças que dependam de revisão/aprovação humana;
3. registrar com precisão os bloqueios externos, limitações de ferramenta e tarefas impossíveis de concluir sem ação humana;
4. entregar um relatório final completo ao ChatGPT estrategista, que avaliará o resultado e definirá o próximo ciclo.

**Não interromper o trabalho apenas porque uma tarefa exige pesquisa adicional, depuração, escolha técnica reversível ou várias etapas.** Investigar alternativas gratuitas e executar a opção segura de menor complexidade.

### 1.1 Autoridade e limites

Autonomia concedida para:
- inspecionar repositório, site público, workflows, documentação, histórico, PRs, branches e resultados de testes;
- executar testes, auditorias, validações e verificações externas não invasivas;
- corrigir bugs e inconsistências em branches isoladas;
- atualizar documentação operacional quando a realidade mudar;
- melhorar código, acessibilidade, SEO técnico, testes e automações, desde que a mudança seja reversível, gratuita e coerente com as decisões;
- criar branches e PRs, preferencialmente draft quando houver qualquer gate humano;
- encerrar branches/PRs comprovadamente obsoletas somente quando não houver perda de trabalho ou risco de apagar conteúdo autoral; caso contrário, documentar e pedir aprovação;
- preparar pacotes científicos/editoriais, metadados e materiais de revisão;
- usar ferramentas já conectadas, respeitando permissões, limites e custos.

**Exigem autorização explícita específica do fundador, mesmo durante este mandato:**
- merge de PR ou alteração direta da `main`, salvo autorização anterior inequívoca para aquela mudança específica;
- deploy/publicação do site em produção;
- publicação, agendamento, alteração de visibilidade, título, descrição, thumbnail, playlist ou comentários de vídeos/Shorts;
- aprovação editorial final de artigos, roteiros, vídeos, thumbnails ou alegações científicas;
- exclusão de dados, arquivos, branches ou histórico com possível perda de trabalho;
- alteração de DNS, domínio, configuração crítica, permissões administrativas, segredos, autenticação ou controles de conta;
- ativação de analytics, cookies, pixels, integrações com dados pessoais ou qualquer tratamento novo de dados;
- gastos, trials que possam cobrar, cartões, serviços pagos ou consumo de créditos de ferramenta sem autorização específica;
- uso público de informações privadas/familiares ou material protegido sem direitos confirmados.

Quando uma dessas ações for necessária, Muse deve concluir toda a preparação possível, abrir PR/documentar o gate e só então chamar o fundador com uma pergunta objetiva e um link exato. Não pedir aprovação antecipada para tarefas que ainda podem ser concluídas sem ela.

### 1.2 Regras permanentes

- Investimento financeiro: R$ 0.
- GitHub é a fonte oficial da verdade operacional.
- Ler integralmente `MASTER_PROMPT.md` e `AGENTS.md`; consultar `PROJECT_CONTEXT.md`, `DECISIONS.md`, `TASKS.md`, `CHANGELOG.md` e documentação específica antes de cada frente.
- Estado real e evidência prevalecem sobre memória, notas antigas ou suposições.
- Revisão humana obrigatória para conteúdo editorial/científico.
- Nenhuma publicação sem autorização explícita.
- Não declarar concluído sem evidência reproduzível.
- Não criar previews públicos, infraestrutura nova ou dependências pagas.
- Não usar créditos do vidIQ ou de outras ferramentas sem autorização específica; o saldo observado na auditoria era insuficiente para auditoria avançada.
- Não usar OAuth, sincronização API do Gemini Notebook, BiepBop ou HyperFrames como fluxo obrigatório: respeitar D-028 e o workflow vigente.
- Não expor segredos, tokens, dados privados ou informações familiares.

---

## 2. Critérios de conclusão

Uma tarefa só pode ser marcada como concluída quando:
1. a condição inicial foi verificada;
2. a correção/ação foi executada;
3. o teste pertinente foi executado;
4. o resultado foi inspecionado;
5. não há regressão conhecida;
6. a documentação operacional foi atualizada quando necessário;
7. há evidência: commit, PR, execução de workflow, URL, captura/resultado ou log.

Usar somente estes estados:
- **Concluída e validada** — execução e validação comprovadas.
- **Preparada para aprovação** — PR/material pronto, aguardando gate humano.
- **Bloqueada externamente** — depende de conta, permissão, plataforma, ferramenta ou terceiro.
- **Não aplicável** — justificativa objetiva.
- **Não iniciada** — explicar prioridade e motivo.

Não usar “concluída” para trabalho apenas planejado, código sem teste, deploy sem verificação ou vídeo sem confirmação de visibilidade.

---

## 3. Fase 0 — Reestabelecer baseline e inventário

### 3.1 Estado do repositório
- [ ] Confirmar branch principal, HEAD, árvore limpa/estado atual, branches remotas e data do último commit.
- [ ] Ler os seis documentos operacionais obrigatórios e registrar suas versões/SHAs.
- [ ] Ler políticas de custo zero, monetização, conteúdo evergreen, pesquisa, segurança, acessibilidade, audiovisual e YouTube.
- [ ] Listar todos os PRs abertos, drafts, checks, conflitos, branches de origem e idade.
- [ ] Distinguir PRs que contêm trabalho útil, PRs duplicadas/obsoletas e PRs que aguardam fundador.
- [ ] Inventariar workflows GitHub Actions, gatilhos, permissões, secrets referenciados (sem revelar valores), dependências e última execução.
- [ ] Registrar baseline de build, testes, deploy e validações do site.
- [ ] Verificar se a documentação contradiz o código ou decisões posteriores; priorizar o estado real e registrar divergências.

### 3.2 Estado do site público
- [ ] Verificar por HTTP as rotas principais: homepage, Sobre, Comece por aqui/Início, Pesquisas, categorias, tags, artigos prioritários, RSS, sitemap, robots.txt e llms.txt.
- [ ] Registrar status HTTP, redirecionamentos, canonical, title, description, robots, conteúdo renderizado e eventuais erros.
- [ ] Verificar links internos quebrados, links externos essenciais, imagens ausentes, recursos mistos e erros de console quando houver navegador disponível.
- [ ] Confirmar se o deploy mais recente corresponde ao HEAD que deveria estar publicado.
- [ ] Separar “build aprovado”, “deploy executado” e “site público verificado”; não tratar como equivalentes.

### 3.3 Baseline YouTube
- [ ] Consultar os vídeos públicos do canal e confirmar os IDs/URLs já documentados.
- [ ] Verificar o estado público atual do vídeo IA v2, seu Short, episódio Autismo e TDAH e seu Short.
- [ ] Confirmar se o episódio agendado para 17/12/2026 às 19h efetivamente entrou no ar; registrar data/hora e URL pública se verificável.
- [ ] Verificar existência e visibilidade das três playlists, sem alterá-las.
- [ ] Verificar associação de cada vídeo/Short à playlist correta; apenas registrar divergências nesta fase.
- [ ] Não inferir métricas de audiência a partir de contagem parcial ou página pública quando Studio for a fonte necessária.
- [ ] Registrar o que é verificável publicamente e o que depende do YouTube Studio.

**Entrega da Fase 0:** baseline datado, inventário de PRs/workflows, tabela de rotas do site e inventário de vídeos/playlists com fonte e limitações.

---

## 4. Fase 1 — Confiabilidade, segurança e cadeia de desenvolvimento

### 4.1 CI, build e deploy
- [ ] Revisar todos os workflows em `.github/workflows/`: gatilhos, permissões mínimas, concorrência, versões de Actions, dependências e exposição de contexto não confiável.
- [ ] Verificar se `build.yml` cobre testes Python, configuração de pesquisa, Astro/TypeScript, build e checagem de páginas/links.
- [ ] Verificar cobertura e paths do workflow `test-scientific-records.yml`; corrigir o gap documentado para `scripts/research_classification.py`, `tests/test_research_classification.py` e `config/research-topics.json`, se ainda existir.
- [ ] Garantir que workflows de PR não executem código privilegiado com secrets desnecessários.
- [ ] Verificar versões e referências de Actions; priorizar SHA pinning ou política consistente já adotada pelo projeto, sem atualização indiscriminada.
- [ ] Validar que deploy permanece manual (`workflow_dispatch`) e não é acionado por push/PR.
- [ ] Executar build e testes em branch de trabalho e registrar logs/URLs dos runs.
- [ ] Verificar artefato gerado e rotas críticas; não executar deploy de produção sem autorização.

### 4.2 Proteções do GitHub
- [ ] Inspecionar configurações reais de proteção da branch `main`: PR obrigatório, reviews, status checks, force push, exclusão, linear history e bypass.
- [ ] Inspecionar Dependency graph, Dependabot alerts, security updates, secret scanning, push protection e CodeQL.
- [ ] Habilitar apenas recursos gratuitos e sem impacto de cobrança, quando o agente tiver permissão e a mudança for reversível; caso a configuração de conta/repositório seja sensível ou exija autorização administrativa, preparar instruções e pedir aprovação.
- [ ] Verificar se há secrets expostos no histórico/código sem copiar valores para logs. Se houver indício, não reproduzir o segredo: registrar localização e pedir rotação segura ao responsável.
- [ ] Verificar permissões de tokens e workflows; aplicar least privilege em PR isolada.
- [ ] Revisar Dependabot PRs #79–#81 (ou sucessoras): changelog, breaking changes, checks, compatibilidade e necessidade. Não fazer merge sem autorização.
- [ ] Não fabricar `package-lock.json`; se lockfile genuíno não puder ser gerado com npm/rede disponíveis, registrar bloqueio e manter instalação conforme estado validado.

### 4.3 Qualidade e regressão
- [ ] Executar testes existentes, `npm run check`, `npm run build`, validação de links e testes Python.
- [ ] Corrigir falhas reproduzíveis antes de introduzir melhorias cosméticas.
- [ ] Adicionar testes mínimos para bugs encontrados, sem aumentar desnecessariamente a dependência de ferramentas.
- [ ] Fazer revisão de diffs e verificar que nenhuma tarefa alterou arquivos fora do escopo.
- [ ] Atualizar TASKS/CHANGELOG com resultados reais.

**Gate:** correções podem ser preparadas em PR. Alterações de branch protection, secrets, permissões administrativas ou deploy exigem autorização quando não houver permissão/autorização específica já documentada.

---

## 5. Fase 2 — Site, UX, acessibilidade e integridade de conteúdo

### 5.1 Auditoria funcional e responsiva
- [ ] Inspecionar homepage, navegação, cabeçalho, menu mobile, rodapé, página Sobre, página inicial/comece por aqui, busca, categorias, tags, listagens e artigos.
- [ ] Testar em larguras móveis, tablet e desktop; verificar overflow horizontal, menu, hierarquia, legibilidade, alvos de toque e comportamento dos controles.
- [ ] Testar controles globais de fundo preto/branco/sépia e tamanho de texto; verificar persistência, teclado, foco e estados acessíveis.
- [ ] Conferir contraste, foco visível, ordem de tabulação, landmarks, headings, labels, alt text, links descritivos e semântica.
- [ ] Avaliar WCAG 2.2 AA como referência, distinguindo verificações automatizadas de inspeção manual.
- [ ] Verificar se ajustes de menu mobile já integrados ou pendentes (incluindo PRs de menu e rótulo “Início”) estão coerentes com a versão atual; evitar duplicar trabalho.
- [ ] Testar leitura em dispositivos/tamanhos pequenos e zoom de 200%; registrar limitações quando não houver navegador/dispositivo real.

### 5.2 Correções
- [ ] Corrigir problemas funcionais e acessibilidade com mudanças pequenas e reversíveis.
- [ ] Preservar o visual aprovado, controles existentes e arquitetura simples.
- [ ] Não reintroduzir player de áudio, BiepBop, animações ou recursos experimentais sem decisão.
- [ ] Não alterar a identidade visual aprovada sem autorização.
- [ ] Não adicionar scripts de tracking, cookies não essenciais ou dependências externas.
- [ ] Verificar novamente as páginas afetadas após correção e rodar build/testes.

### 5.3 Conteúdo e integridade editorial do site
- [ ] Inventariar artigos publicados e metadados: título, slug, data, canonical, descrição, imagem, referências e links internos.
- [ ] Identificar links quebrados, referências incompletas, conteúdo duplicado, páginas órfãs e divergências entre categorias/tags.
- [ ] Verificar se cada artigo mantém referências rastreáveis e separação entre evidência, interpretação, experiência profissional e hipótese.
- [ ] Não reescrever conteúdo científico nem alterar conclusões sem revisão humana; preparar apontamentos ou PR editorial para aprovação.
- [ ] Verificar a conformidade com D-014: não copiar abstracts ou textos integrais de terceiros; manter apenas metadados, links e licenças/direitos verificados.
- [ ] Revisar página Sobre e texto de apoio Pix quanto à consistência documental; não alterar payload, chave, QR, beneficiário ou dados financeiros sem autorização.

**Entrega da Fase 2:** relatório UX/acessibilidade por severidade, bugs corrigidos em PRs, evidências de teste e lista de pendências que exigem inspeção humana.

---

## 6. Fase 3 — Pesquisa científica e automação research-first

- [ ] Auditar `docs/research-engine.md`, `config/research-topics.json`, scripts, adaptadores, fila editorial, deduplicação, classificação e workflows.
- [ ] Confirmar os quatro domínios A/B/C/D e suas interseções, evitando que o foco 2e/neurodiversidade seja diluído ou que UX/sistemas/acessibilidade sejam excluídos.
- [ ] Verificar provedores habilitados e regras de consulta, limites, janelas, proveniência e tratamento de falhas.
- [ ] Validar adaptadores OpenAlex, Crossref, PubMed e Europe PMC; conferir normalização de DOI/PMID/PMCID, deduplicação e metadados.
- [ ] Executar testes offline/mocks sem consumir APIs pagas.
- [ ] Executar uma descoberta real apenas por fonte aberta e dentro dos limites gratuitos já aprovados; não aumentar frequência, limite ou escopo de coleta sem evidência.
- [ ] Se o disparo manual exigir clique na interface do GitHub e não estiver disponível ao agente, deixar o workflow preparado e solicitar ao fundador somente esse clique, com link direto e instrução de uma etapa.
- [ ] Inspecionar amostra de registros: datas, autores, título, periódico, identificadores, links, licença e status de acesso; sinalizar metadados ausentes/ambíguos.
- [ ] Confirmar que pacotes de pesquisa não incorporam abstracts/resumos nem texto integral de terceiros (D-014).
- [ ] Confirmar que nenhum artigo ou pacote científico é publicado automaticamente.
- [ ] Corrigir bugs do pipeline em PR, criar testes de regressão e atualizar documentação.
- [ ] Preparar dossiês editoriais com pergunta, população, método, resultados, limitações, conflitos e links primários; não transformar a coleta em conclusão científica automática.

**Entrega da Fase 3:** evidência da execução (ou bloqueio), amostra auditada, resultados de testes, falhas conhecidas e recomendações de confiabilidade.

---

## 7. Fase 4 — SEO, GEO, indexação e descoberta

### 7.1 SEO técnico
- [ ] Verificar canonical, sitemap, robots.txt, RSS, llms.txt, metadados Open Graph, títulos, descrições e dados estruturados.
- [ ] Conferir URLs absolutas, domínio canônico e ausência de caminhos antigos/duplicados.
- [ ] Validar sitemap XML, URLs listadas, códigos HTTP, canonicalização e exclusão de páginas não indexáveis.
- [ ] Verificar páginas 404, redirecionamentos e links internos entre artigos, páginas de tema, categorias e conteúdo introdutório.
- [ ] Avaliar performance e Core Web Vitals com ferramentas gratuitas já disponíveis, sem instalar serviços externos pagos.
- [ ] Verificar que conteúdo essencial é renderizado no HTML e não depende de JavaScript desnecessário.
- [ ] Validar `llms.txt` e “Comece por aqui” como recursos informativos, sem alegar que garantem citação por mecanismos de IA.

### 7.2 Indexação e mensuração
- [ ] Consultar Search Console se a integração estiver disponível; registrar data, propriedade, período e dimensões.
- [ ] Verificar o processamento do sitemap submetido em 15/12/2026 e a evolução das URLs desconhecidas.
- [ ] Não reenviar sitemap repetidamente; seguir a rotina documentada e priorizar inspeção de páginas importantes.
- [ ] Se Search Console não estiver conectado/disponível, registrar bloqueio e não simular dados.
- [ ] Não ativar GA4 nem instalar tag (PR #31) sem revisão de privacidade, consentimento, finalidade, retenção, minimização e atualização da política.
- [ ] Usar apenas dados agregados de Search Console, YouTube Studio e GitHub Traffic; não combinar plataformas como pessoas únicas.
- [ ] Produzir baseline com cliques, impressões, CTR, posição, páginas e consultas quando existirem dados.

### 7.3 GEO e conteúdo evergreen
- [ ] Verificar se páginas introdutórias respondem claramente o que é 2e, para quem é relevante, limites conceituais e caminhos de aprofundamento.
- [ ] Revisar títulos e subtítulos para intenção de busca e linguagem natural, sem keyword stuffing.
- [ ] Identificar lacunas de conteúdo evergreen a partir das pesquisas e dúvidas reais documentadas.
- [ ] Mapear cada tema a uma página/artigo existente ou proposta, evitando canibalização e conteúdo redundante.
- [ ] Não publicar novos artigos sem dossiê científico, revisão humana e autorização.
- [ ] Não prometer posições, tráfego, indexação ou citações de IA.

**Entrega da Fase 4:** auditoria SEO/GEO, baseline com período/fonte, erros corrigidos e backlog editorial priorizado.

---

## 8. Fase 5 — YouTube: canal, catálogo, playlists e operação

### 8.1 Verificação do canal e catálogo
- [ ] Confirmar canal oficial `@2exlab` e URL/identificador correspondente.
- [ ] Conferir vídeos e Shorts existentes, título, descrição, visibilidade, data, duração e playlist, usando fonte apropriada.
- [ ] Confirmar o estado do episódio Autismo e TDAH agendado para 17/12/2026 às 19h e do Short correspondente.
- [ ] Conferir o vídeo IA v2 e o Short já documentados como públicos.
- [ ] Verificar se os Shorts estão associados às playlists adequadas; a pendência já consta em `docs/youtube/PLAYLISTS.md`.
- [ ] Conferir as três playlists documentadas: Descobertas científicas, Tecnologia que inclui e O QUE É? — Glossário 2e & Neurodiversidade.
- [ ] Não criar playlists adicionais nem reordenar/editar playlists existentes.
- [ ] Corrigir apenas divergências documentais com evidência; alterações no YouTube exigem autorização explícita.

### 8.2 Descrições e metadados
- [ ] Conferir nos metadados já publicados a linha Pix obrigatória da D-026: “Apoie voluntariamente o 2ex-lab: https://2exlab.github.io/sobre/#apoie”.
- [ ] Verificar presença de referências, contexto, disclosure, links para site e vídeo principal/Short, conforme aplicável.
- [ ] Verificar se cada Short possui contexto próprio e direciona ao vídeo principal e ao site.
- [ ] Não editar vídeos/metadados públicos sem autorização; preparar propostas de correção e aguardar aprovação.
- [ ] Não presumir que links clicáveis, comentário fixado ou vídeo relacionado estejam disponíveis enquanto a verificação avançada do YouTube estiver pendente.

### 8.3 Verificação avançada e métricas
- [ ] Registrar o estado da verificação avançada apenas se houver acesso ao YouTube Studio; não tentar contornar controles da plataforma.
- [ ] Não solicitar ao fundador procedimentos repetitivos; se a plataforma exigir documento, telefone ou ação pessoal, explicar uma única vez o bloqueio e aguardar.
- [ ] Consultar métricas nativas do YouTube Studio quando o acesso estiver autorizado: impressões, CTR, visualizações, duração média, retenção, tempo de exibição, inscritos, origem de tráfego e desempenho por formato.
- [ ] Registrar períodos e datas; separar métricas públicas de analytics privados.
- [ ] Não usar créditos vidIQ sem autorização específica. Saldo/custo observado na auditoria de 17/12: 3 créditos disponíveis, auditoria avançada exigia 10 e não foi executada.
- [ ] Não adquirir créditos, iniciar trial ou assinar plano.
- [ ] Se analytics não puderem ser acessados, produzir uma lista precisa dos dados necessários e do caminho mais curto para o fundador fornecê-los.

### 8.4 Conformidade editorial e operação
- [ ] Confirmar aderência à D-028 e `docs/youtube/WORKFLOW.md`: pacote/dossiê → produção A1+B4 → revisão humana → upload Privado pelo YouTube Studio → autorização específica para publicação/agendamento.
- [ ] Confirmar o limite de duração: vídeos principais abaixo de 15 minutos, com margem; referência operacional de 13min30s no pacote de produção quando aplicável.
- [ ] Confirmar 1 Short derivado por episódio, sem exigir B-roll genérico ou etapas experimentais.
- [ ] Verificar se o padrão técnico e acessível está documentado: 16:9, 2560×1440, fundo preto, A1+B4, textos no topo, SRT revisada, pronúncia “two ex lab”, áudio em torno de -14 LUFS; Short 1080×1920 com legendas incorporadas curtas.
- [ ] Conferir pacote do Episódio 02 (PR #86) e biblioteca de pacotes (PR #83); completar somente com fontes/textos originais recuperáveis e verificáveis.
- [ ] Preservar PR #78/HyperFrames como histórico, sem reintegrar etapas rejeitadas.
- [ ] Não gerar, fazer upload, agendar ou publicar um novo vídeo sem aprovação humana do material final e autorização específica.
- [ ] Não responder comentários em nome do canal sem aprovação do fundador.

**Entrega da Fase 5:** inventário do canal, vídeos/Shorts/playlists confirmados, metadados auditados, métricas disponíveis e bloqueios do Studio.

---

## 9. Fase 6 — Governança, documentação e fila de PRs

- [ ] Reconciliar `TASKS.md` com a situação real: fechar itens concluídos com evidência, manter gates humanos abertos e remover duplicações apenas quando comprovadamente redundantes.
- [ ] Atualizar `PROJECT_CONTEXT.md` se houver mudança duradoura no estado do sistema, evitando repetir listas de tarefas.
- [ ] Atualizar `CHANGELOG.md` com mudanças realmente integradas; não registrar PR aberta como funcionalidade publicada.
- [ ] Registrar decisões novas em `DECISIONS.md` somente quando houver decisão duradoura; não criar decisões para escolhas triviais de implementação.
- [ ] Verificar documentação de D-026, D-028, D-029, D-030 e D-031 e eliminar contradições factuais sem alterar decisões aprovadas.
- [ ] Reconciliar PRs #93, #96, #97, #100 e outras que estejam abertas, verificando estado atual antes de agir.
- [ ] Preservar em draft as PRs que aguardam revisão do fundador ou autorização de merge/deploy.
- [ ] Revisar PRs Dependabot #79–#81 com evidências e recomendação individual; não fazer merge sem autorização.
- [ ] Manter PR #31 (GA4) em draft/bloqueada por política de privacidade.
- [ ] Tratar PR #83 e #86 conforme as dependências de material editorial; não declarar biblioteca completa sem recuperar os originais.
- [ ] Não apagar branches nem fechar PRs com conteúdo útil sem confirmar que o trabalho foi preservado.
- [ ] Criar um índice simples das PRs pendentes com: número, finalidade, estado, checks, risco, dependência, ação recomendada e gate.
- [ ] Garantir que cada PR contenha objetivo, escopo, testes, riscos, evidências e instruções de revisão.

---

## 10. Fase 7 — Sustentabilidade operacional e monetização ética

- [ ] Confirmar que nenhuma funcionalidade atual introduz cobrança, trial, API paga, serviço externo pago ou dependência de cartão.
- [ ] Revisar links de apoio Pix e a página Sobre sem realizar transações ou testes financeiros.
- [ ] Verificar que descrições futuras de vídeos usam o link de apoio da D-026.
- [ ] Conferir se recomendações tecnológicas/editoriais possuem pertinência real, alternativas gratuitas, custos totais e limitações.
- [ ] Não aderir a afiliados, marketplaces, patrocinadores ou programas sem decisão explícita.
- [ ] Não inserir publicidade invasiva, pixels ou rastreamento comportamental.
- [ ] Avaliar a carga operacional real: número de etapas manuais, retrabalho, dependências de ferramentas, pontos frágeis e tempo aproximado por ciclo (estimativa identificada como tal).
- [ ] Recomendar simplificações que reduzam esforço do fundador sem degradar rigor, privacidade ou qualidade.

---

## 11. Fase 8 — Teste integrado e encerramento

Antes de encerrar:
- [ ] Executar novamente todos os testes automatizados disponíveis.
- [ ] Executar build completo e checagem de links.
- [ ] Fazer inspeção das rotas públicas alteradas, quando houver deploy autorizado; sem deploy, validar preview local/artefato e deixar explícito que produção não foi testada.
- [ ] Fazer revisão final de acessibilidade e responsividade das páginas alteradas.
- [ ] Verificar que deploy continua manual e que nenhum conteúdo foi publicado sem autorização.
- [ ] Conferir que nenhum segredo, dado pessoal ou informação familiar foi exposto.
- [ ] Conferir que não houve gasto ou consumo de créditos não autorizado.
- [ ] Verificar diffs, commits, PRs, workflows e documentação.
- [ ] Atualizar TASKS/CHANGELOG/PROJECT_CONTEXT conforme o resultado real.
- [ ] Criar relatório final para o ChatGPT estrategista, seguindo o modelo abaixo.

---

## 12. Modelo obrigatório do relatório final para o estrategista

O relatório deve ser um documento único, completo, verificável e objetivo. Incluir:

### A. Resumo executivo
- Data/hora de encerramento e branch/commit analisados.
- Estado geral do site, infraestrutura, pesquisa, YouTube e governança.
- Principais ganhos concretos.
- Riscos remanescentes que merecem decisão estratégica.

### B. Matriz de tarefas
Para cada item deste plano:
- ID/seção;
- estado final;
- o que foi feito;
- arquivos/rotas/recursos afetados;
- teste executado;
- evidência com link direto;
- limitações e pendências.

### C. Estado técnico
- Branch principal e HEAD.
- PRs abertas/drafts e recomendação de cada uma.
- Workflows, últimos runs, checks e deploy.
- Resultado de build, testes, validação de links e auditorias.
- Segurança: configuração verificada, configuração não acessível e riscos.

### D. Estado do site
- Rotas testadas, status HTTP, canonical, sitemap, robots, RSS, llms.txt.
- UX/acessibilidade: achados por severidade, correções e testes.
- SEO/GEO: estado técnico e indexação, com período e fonte.
- Artigos: problemas encontrados sem reescrever conteúdo editorial sem aprovação.

### E. Estado científico/editorial
- Provedores e adaptadores verificados.
- Execuções reais versus testes simulados.
- Amostra de metadados validada.
- Conformidade D-014.
- Dossiês/pacotes prontos, incompletos ou bloqueados.

### F. Estado do YouTube
- Canal/handle e vídeos/Shorts com URLs e visibilidade confirmada.
- Playlists e associações verificadas.
- Metadados e linha Pix.
- Analytics disponíveis, período e fonte; listar expressamente o que não foi acessado.
- Verificação avançada e demais bloqueios de Studio.
- Pacotes em produção e gates de aprovação.

### G. Governança e custo
- Decisões/documentos atualizados.
- Mudanças não integradas e por quê.
- Confirmação de investimento zero e créditos consumidos (ou não).
- Ações públicas executadas: declarar explicitamente “nenhuma” quando for o caso.

### H. Recomendações estratégicas
- No máximo 5 prioridades seguintes, ordenadas por impacto e dependência.
- Decisões que realmente exigem o fundador.
- Uma recomendação principal, não uma lista aberta de alternativas.

### I. Declaração de integridade
Declarar explicitamente:
- o que foi confirmado;
- o que foi apenas inferido;
- o que não pôde ser verificado;
- o que depende de ação humana;
- se houve ou não publicação/deploy/alteração de conta.

O relatório deve permitir que o ChatGPT estrategista avalie o trabalho sem precisar reconstruir toda a sessão. Não omitir falhas, tentativas malsucedidas ou limitações relevantes.

---

## 13. Condições de parada e escalonamento

Muse só deve interromper uma tarefa e chamar o fundador quando:
1. for necessária uma autorização expressamente reservada a ele na seção 1.1;
2. faltar acesso pessoal/administrativo que não possa ser obtido por ferramenta conectada;
3. uma plataforma exigir verificação de identidade, telefone, documento, pagamento ou confirmação pessoal;
4. houver risco concreto de perda de dados, exposição de segredo, privacidade ou impacto público;
5. houver ambiguidade editorial/científica que possa alterar substancialmente o significado ou a credibilidade do conteúdo;
6. houver divergência entre instruções canônicas que não possa ser resolvida consultando decisões mais recentes e o estado real.

Ao escalar:
- concluir todo o trabalho preparatório possível;
- apresentar o bloqueio específico e sua consequência;
- fornecer link direto e instrução mínima;
- não enviar perguntas múltiplas;
- continuar as demais tarefas independentes.

Se não houver bloqueios, concluir o plano e entregar o relatório final.

---

## 14. Referências operacionais

Documentos canônicos a consultar e manter alinhados:
- `MASTER_PROMPT.md`
- `AGENTS.md`
- `PROJECT_CONTEXT.md`
- `DECISIONS.md`
- `TASKS.md`
- `CHANGELOG.md`
- `docs/research-engine.md`
- `docs/zero-cost-policy.md`
- `docs/monetization.md`
- `docs/evergreen-content.md`
- `docs/youtube/EDITORIAL_MASTER.md`
- `docs/youtube/WORKFLOW.md`
- `docs/youtube/PLAYLISTS.md`
- `docs/youtube/VIDEO_LOG_TEMPLATE.md`
- `docs/audiovisual-editorial.md`

**Instrução final a Muse:** execute este plano como responsável operacional, não como mero consultor. Trabalhe em lotes pequenos e seguros, preserve rastreabilidade, valide cada entrega e avance sem solicitar microaprovações. Ao terminar o máximo possível, entregue o relatório final completo ao ChatGPT estrategista. Não ultrapasse os gates humanos definidos neste documento.
