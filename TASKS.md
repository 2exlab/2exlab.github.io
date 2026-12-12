# TASKS — Quadro operacional do 2ex-lab

**Regra:** status deve refletir evidência atual. Não marcar como concluído apenas porque foi discutido ou planejado.

## Próximas ações

### P0 — Publicação científica aprovada (2026-12-11)
- [x] Concluir revisão humana e aprovação editorial individual dos seis artigos preparados nesta rodada.
- [x] Integrar os quatro artigos de IA × 2e, coexistência autismo/TDAH, escala brasileira AH/SD + TDAH e processamento sensorial AH/SD + TDAH pelo PR #68.
- [x] Integrar o artigo sobre leitura e escrita na adolescência com altas habilidades e dislexia pelo PR #71.
- [x] Integrar o artigo sobre experiências escolares de adultos autistas com altas habilidades pelo PR #72.
- [x] Executar o workflow manual de deploy do GitHub Pages no commit `931a12e3753b4284c8cf1009dad0a525f7fe5ba9`; build e deploy concluídos com sucesso na execução [#48810812433](https://github.com/2exlab/2exlab.github.io/actions/runs/48810812433), incluindo validação das páginas/links internos e submissão do sitemap ao IndexNow.
- [ ] Verificar por requisição externa as seis URLs públicas e o sitemap; a tentativa nesta sessão falhou por indisponibilidade de resolução DNS no ambiente, portanto a disponibilidade pública ainda não foi confirmada independentemente.
- [ ] Executar nova descoberta real pelo workflow [Discover scientific literature](https://github.com/2exlab/2exlab.github.io/actions/workflows/discover-research.yml), selecionando `main` e clicando em **Run workflow**; o conector disponível não oferece `workflow_dispatch`.
 
### P0 — Renderizador HyperFrames e Episódio 01 (D-024)
**Estado:** primeiro MP4 completo gerado pelo CI (170,7 s, 1920×1080, H.264, áudio AAC, SRT e artifact). A inspeção automatizada encontrou uma sobreposição de legendas e apontamentos informativos de transição; a implementação foi endurecida com intervalo mínimo de 80 ms, legendas de 44 px e bloqueio de warnings/oclusões. A nova execução está pendente. Nenhuma publicação, transferência ou deploy foi executado.
- [x] Recuperar o estado real da `main`, do pacote de produção do Episódio 01 e da implementação HyperFrames já testada na PR #63.
- [x] Não integrar a PR #63 diretamente: ela estava baseada em documentação e decisões antigas; encerrada como obsoleta, sem merge, com branch preservada apenas como referência histórica.
- [x] Criar renderer 16:9 que consome o pacote versionado, preserva as sete cenas e produz narração local, transcrição alinhada, legendas queimadas e arquivo SRT.
- [x] Criar workflow de CI com artifact do GitHub Actions de revisão, retenção de um dia e sem preview público.
- [x] Confirmar testes offline do renderer, testes científicos/editoriais e build do site verdes na execução de 11/12/2026; render real ainda em andamento.
- [x] Validar parser, testes offline, HyperFrames check inicial e render real: o primeiro render foi bloqueado pelo gate de qualidade (131,2 s; 14 erros de layout; nenhum MP4 liberado).
- [x] Ajustar a velocidade inicial da narração para 0,76, acrescentar retenção final de 0,8 s e preservar relatório detalhado/artefato diagnóstico quando o gate falhar.
- [x] Corrigir a sobreposição entre legenda e marca, movendo a assinatura para o topo, e aplicar piso tipográfico de 28 px.
- [x] Corrigir os 14 erros de layout iniciais e gerar MP4 técnico 1920×1080 com áudio; a primeira versão completa passou no gate de formato/duração.
- [ ] Validar a nova execução com gate estrito: zero warnings de layout e zero ocorrências de sobreposição/oclusão; revisar a legibilidade móvel após ampliar as legendas para 44 px.
- [ ] Conferir duração de 150–195 s, legibilidade, sincronização, pronúncia, direção de arte e fidelidade científica em revisão humana.
- [ ] Somente após revisão e autorização específica, transferir manualmente como Privado para avaliação no YouTube Studio.
- [ ] Manter vídeo privado até autorização explícita posterior para publicação ou agendamento.


### P0 — Esteira científica compartilhada (D-011)
- [x] Recuperar e confirmar o fluxo previamente acordado: Crossref/OpenAlex/PubMed/Europe PMC → seleção e deduplicação → dossiê científico → roteiro/fontes/direção visual → pacote editorial único → revisão humana.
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
- [x] Retirar do fluxo ativo o sincronizador de ingestão externo; o pacote editorial versionado passa a alimentar diretamente o renderizador HyperFrames.
- [x] Não executar a configuração OAuth nem a sincronização por API no fluxo audiovisual atual; substituídas pela renderização local D-024.
- [x] Registrar HyperFrames como motor principal de composição e renderização audiovisual (D-024); a validação do Episódio 01 permanece na tarefa P0 específica acima.
- [x] Registrar revisão humana e autorização explícita como portões obrigatórios; execução de cada episódio permanece na tarefa P0 D-024.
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
- [ ] Consultar cobertura/indexação no Google Search Console e Bing Webmaster Tools.

### P1 — Higiene de pull requests e governança
- [x] Encerrar PRs #23 e #24 como supersedidos: as regras de tendências, metadados e revisão humana já estão na `main`.
- [x] Converter PR #31 (GA4) em draft; não integrar sem avaliação de privacidade/consentimento e autorização do fundador.
- [ ] Executar a descoberta real corrigida pela interface do GitHub Actions; o conector não oferece `workflow_dispatch`. PR #52 (inbox de 07/12) foi convertido em draft por estar desatualizado em relação ao PR #65; PR #53 permanece draft e baseado na branch histórica do #52. Não integrar nenhum dos dois inboxes. Depois da nova descoberta, reconciliar PR #53 preservando somente dossiê/pacote autorais.
- [ ] Manter PR #63 em draft e adiar qualquer avaliação, renderização ou upload do MP4 até nova solicitação do fundador.

### P2 — Automação e distribuição
- [ ] Mapear workflows, gatilhos, permissões, limites e riscos de custo.
- [ ] Verificar descoberta de literatura aberta e limites das fontes utilizadas.
- [x] Definir pipeline de preparação sem publicação científica automática não aprovada.
- [x] Definir reaproveitamento para YouTube e formatos audiovisuais sem dependências pagas.

### P2 — Sustentabilidade
- [x] Conferir payload Pix e checksum do código apresentado na página.
- [ ] Testar leitura óptica do QR em aparelho físico; não realizar pagamento de teste.
- [x] Manter monetização discreta, voluntária e subordinada à independência editorial.

### P1 — Distribuição, monetização ética e participação (D-023, 2026-12-11)

- [x] Recuperar o estado do Search Console, GA4 e YouTube: 0 cliques/impressões GSC nos últimos 28 dias; URLs prioritárias desconhecidas pelo Google; GA4 configurado administrativamente, mas sem tag no site; canal YouTube @2exlab sem vídeos/inscritos/visualizações na consulta.
- [x] Manter PR #31 (GA4) em draft; não instalar rastreamento sem revisão de privacidade/consentimento.
- [x] Criar biblioteca /recursos/ com recursos de acessibilidade documentados oficialmente, sem comissão, e espaço dinâmico para recomendações ligadas a artigos publicados; ampliar schema para registrar adequação, acessibilidade, privacidade, custo, limitações e evidência.
- [x] Pesquisar três conjuntos de recursos gratuitos/nativos (Android Reading mode, Windows 11 Accessibility, iPhone Speak Screen/Selection), registrar requisitos, limites e privacidade em docs/resource-evaluation.md; não atribuir eficácia clínica nem declarar testes práticos não realizados.
- [x] Criar /participar/ com sugestões por e-mail e RSS, sem formulário, cadastro ou comentários.
- [x] Criar /privacidade/ com descrição factual dos dados e recursos atualmente presentes.
- [x] Adicionar CTA de participação, compartilhamento Bluesky e cópia de link nos artigos; adicionar links institucionais e novas rotas ao sitemap.
- [x] Registrar baseline e rotina mínima em docs/distribution-measurement.md; atualizar política de monetização e padrão Evergreen.
- [x] CI do PR validado na execução #633 (commit 63125cad): testes offline, Astro/TypeScript, build e validação de páginas/links internos concluídos com sucesso.
- [x] Integrar PR #76 por squash em 2026-12-11 (merge commit `190480c7d283ff29f4d4e63933948612d9a403d2`); build da `main` aprovado na execução [#48840990398](https://github.com/2exlab/2exlab.github.io/actions/runs/48840990398). Deploy manual não executado.
- [ ] Revisão humana final do conteúdo, leitura em dispositivo móvel e navegação por teclado/contraste antes do próximo deploy manual.
- [ ] Conferir no Search Console se https://2exlab.github.io/sitemap.xml já está submetido/processado; se não, submeter uma única vez e acompanhar o estado.
- [ ] Reinspecionar homepage, páginas centrais e artigos prioritários após o Google processar o sitemap.
- [x] Pesquisar programas de afiliados compatíveis com Brasil: Awin (inscrição publisher gratuita, programas individuais sujeitos a aprovação), Amazon Associados (três vendas qualificadas em 180 dias; adiar candidatura) e Hotmart (cadastro gratuito, seleção de produtos exige diligência reforçada). Relatório em docs/affiliate-programs-research.md; nenhuma conta ou dado financeiro foi enviado.
- [ ] Após indexação e sinais iniciais de audiência, reavaliar a candidatura à Awin e programas específicos; não aderir a produtos genéricos.
- [ ] Selecionar os primeiros recursos apenas após avaliação individual de utilidade, evidência, acessibilidade, privacidade, custo e alternativas; não inventar recomendações ou links comissionados.
- [ ] Validar demanda antes de desenvolver produtos digitais próprios ou publicar ofertas de serviços; manter serviços clínicos fora do escopo.
- [ ] Atualizar o baseline mensal após surgirem dados orgânicos e vídeos públicos; nenhuma publicação audiovisual sem seguir D-024.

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


### P2 — Diretriz audiovisual (D-010; operacionalizada pela D-024)
- [x] Registrar diretriz audiovisual integrada à D-008, com pesquisa, narrativa, linguagem visual, acessibilidade, ferramentas e revisão humana.
- [x] Escolher e documentar a pauta do Episódio 01 após triagem editorial e pesquisa científica.
- [x] Montar dossiê de evidências e definir pergunta central, público, promessa e arco narrativo.
- [x] Preparar roteiro autoral e plano visual/storyboard com fontes verificáveis.
- [x] Definir HyperFrames como motor de composição/renderização e documentar o fluxo de revisão (D-024).
- [ ] Revisar roteiro, peça audiovisual, legendas, thumbnail e descrição; registrar revisão humana.
- [ ] Obter autorização explícita do fundador antes de publicar ou agendar o episódio no YouTube.
- [ ] Avaliar esforço, qualidade e dados disponíveis após o primeiro episódio antes de derivar Shorts ou iniciar podcast/Spotify.

### P0 — Aplicação editorial do princípio ciência ↔ tecnologia (D-012)

- [x] Registrar como diretriz permanente o paralelo entre ciência e tecnologia quando pertinente, com recomendações não invasivas e centradas nas pessoas.
- [x] Delimitar a perspectiva profissional do fundador em UX, gestão de sistemas e tecnologia, separando-a de evidência científica e autoridade clínica.
- [ ] Aplicar a diretriz ao próximo ciclo editorial (artigos e audiovisual), com revisão de evidências, limitações, acessibilidade, privacidade, custos e alternativas não digitais.
- [ ] Revisar páginas institucionais e modelos editoriais para incorporar a perspectiva profissional apenas onde agregue valor, sem alterar conteúdo público sem revisão e autorização.

### P1 — Episódio 01: direção de arte e validação visual

- [x] Definir a direção de arte-base: azul-marinho profundo, azul-petróleo, âmbar; estética editorial científica minimalista e sofisticada; continuidade visual baseada na imagem-mestra do fundador.
- [x] Registrar regras de consistência visual e acessibilidade em docs/audiovisual-editorial.md.
- [x] Marcar as anotações antigas de produção como históricas; o pacote canônico atual é `docs/production-packages/episodio-01-altas-habilidades-aprendizagem-2e.md`.
- [ ] Recuperar a imagem-mestra original e conferir códigos cromáticos, traços, geometria, textura e tipografia antes de declarar fidelidade visual exata.
- [ ] Extrair códigos HEX e características exatas de traço, geometria, textura e tipografia da imagem-mestra quando o arquivo estiver disponível no pacote de produção.
- [ ] Revisar novamente vídeo completo, áudio, legendas, créditos, descrição e thumbnail; registrar revisão humana.
- [ ] Obter aprovação explícita do fundador antes de publicar/agendar no YouTube.

### P1 — Pacote canônico de produção do Episódio 01
- [x] Consolidar em um único pacote Markdown a pauta, dossiê de evidências, roteiro falado, direção de arte e storyboard: docs/production-packages/episodio-01-altas-habilidades-aprendizagem-2e.md.
- [x] Incluir fontes científicas, DOI/URLs, limites de generalização e ressalvas específicas do estudo selecionado.
- [x] Manter fontes e pacote no repositório versionado; o renderizador consome o roteiro e o storyboard diretamente, sem cópia manual.
- [ ] Gerar o MP4 do Episódio 01 pelo workflow HyperFrames e revisar conteúdo, imagens, áudio e legendas.
- [ ] Corrigir discrepâncias e obter aprovação explícita antes de qualquer publicação.


### P0 — Integridade dos metadados da descoberta (2026-12-09)
- [x] Corrigir a filtragem de datas futuras em OpenAlex, PubMed, Europe PMC, Crossref e registros já existentes; registrar quantos registros foram descartados (PR #65, integrado).
- [x] Normalizar PMCID retornado pelo PubMed quando o campo incluir rótulos adicionais e rejeitar identificadores que sejam apenas NIHMS (PR #65, integrado).
- [x] Atualizar a descrição do workflow para refletir OpenAlex, PubMed e Europe PMC, com Crossref como enriquecedor (PR #65).
- [x] Atualizar a documentação técnica para refletir a precedência operacional da D-021 então vigente sobre a integração histórica de ingestão externa (PR #65).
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
- [ ] Revisão humana do fundador e aprovação editorial individual dos quatro artigos antes de alterar o status para `approved` ou `published`; D-022 registra delegação condicional, sem revogar D-002.
- [ ] Após a revisão, integrar os artigos aprovados e executar o fluxo de publicação manual; não executar deploy sem autorização explícita e validação final.


### P0 — Fechamento do gate audiovisual e linha editorial de tecnologia (2026-12-12)
- [x] Manter a PR #78 isolada, sem adicionar ferramentas, integrações ou etapas técnicas para o fundador.
- [x] Ajustar a velocidade padrão Kokoro de 0,76 para 0,90, preservando a voz feminina pt-BR e o processamento local.
- [x] Definir linha editorial própria de comparativos, UX e acessibilidade para o YouTube, sem confundi-la com a linha de divulgação científica.
- [x] Documentar critérios de teste, privacidade, comparação, transparência comercial e monetização afiliada ética.
- [ ] Revisão humana integral do MP4 final, incluindo naturalidade da voz, pronúncia, sincronização, legibilidade móvel e fidelidade científica/visual.
- [ ] Somente após aprovação humana e autorização explícita, decidir sobre integração da PR e publicação.
