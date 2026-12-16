# Fluxo editorial multiplataforma — 2ex-lab

> **Fonte canônica do fluxo do YouTube:** `docs/youtube/` (D-028, reescrita em 15/12/2026, fluxo verificado em 14–15/12/2026). Este documento trata do pipeline editorial multiplataforma e aponta para `docs/youtube/` para produção, upload e publicação no canal, sem duplicar fluxo divergente. Seções marcadas como históricas são registro, não procedimento vigente.

## Objetivo

Transformar uma pauta relevante em um conjunto de entregáveis coerentes, reduzindo retrabalho sem automatizar decisões científicas. O fluxo deve operar com investimento financeiro de R$ 0, preservar a independência editorial e exigir aprovação humana antes de qualquer publicação.

## Princípios inegociáveis

1. Evidência antes de tendência, alcance ou comissão.
2. Uma fonte científica validada pode originar vários formatos, mas cada formato deve acrescentar valor próprio.
3. IA pode apoiar descoberta, organização, síntese e adaptação; não é revisora humana nem autora de validação científica.
4. Nenhum rascunho, roteiro ou mídia gerada é publicado automaticamente.
5. Não ativar APIs pagas, serviços com cobrança por uso, cartões ou faturamento. Seguir `docs/zero-cost-policy.md`.
6. Se a evidência for fraca, conflitante ou preliminar, isso deve aparecer no texto e pode justificar não publicar.
7. Conteúdo comercial nunca determina pauta, conclusão ou destaque editorial.

## Etapas do fluxo

### 1. Descoberta e registro da pauta

Fontes preferenciais: artigos revisados por pares, revisões sistemáticas, meta-análises, repositórios acadêmicos, DOI, OpenAlex e páginas institucionais de pesquisa. Notícias e tendências podem sugerir perguntas, mas não substituem a fonte primária.

Registrar:
- pergunta central e público a quem ela interessa;
- fonte primária, DOI/URL, data de publicação e tipo de estudo;
- população/amostra, método e principais limitações, quando disponíveis;
- se é estudo revisado por pares, preprint, relatório ou notícia;
- origem editorial: descoberta científica, tendência da internet, pergunta da comunidade ou acontecimento noticioso;
- data em que a tendência foi observada e URL pública, quando aplicável.

### 2. Triagem editorial

Pontuar de 0 a 2 cada critério: (a) relevância para 2e/neurodivergências; (b) qualidade e transparência da evidência; (c) novidade ou utilidade pública; (d) possibilidade de explicar sem extrapolar; (e) perguntas reais que o conteúdo responde.

A pontuação organiza a fila, não substitui julgamento editorial. Rejeitar ou adiar pautas sem fonte verificável, com risco de desinformação, causalidade indevida, diagnóstico individual ou extrapolação comercial.

### 3. Dossiê de evidências

Antes de redigir, produzir um dossiê interno com:
- referência bibliográfica completa e link persistente;
- pergunta, desenho do estudo e amostra;
- resultados observados, sem transformar associação em causalidade;
- limitações, conflitos de interesse e financiamento, se informados;
- o que o estudo permite afirmar;
- o que ainda não permite afirmar;
- contexto com revisões ou fontes independentes relevantes.

Separar explicitamente fatos do estudo, interpretação editorial e perguntas ainda em aberto. Não inventar dados ausentes.

### 4. Pacote SEO e GEO

Definir uma intenção de busca principal e um conjunto pequeno de termos relacionados antes de escrever.

Entregáveis:
- palavra-chave principal em linguagem natural;
- 3–6 palavras-chave de cauda longa em forma de dúvidas específicas;
- entidades e conceitos relacionados, incluindo sinônimos em português e inglês quando úteis;
- título claro, descrição, slug e resumo-resposta;
- estrutura H2/H3 organizada em perguntas reais;
- respostas diretas, definições precisas e contexto suficiente para não induzir erro;
- links internos para conceitos e artigos relacionados;
- referências primárias e datas de publicação/atualização;
- sugestão de dados estruturados compatíveis com o conteúdo real.

Não usar repetição artificial de palavras-chave, FAQs fabricadas, páginas quase duplicadas ou afirmações de autoridade não comprovadas. GEO significa tornar o conteúdo claro, citável, rastreável e contextualizado para mecanismos de busca e sistemas de resposta; não prometer posicionamento.

### 5. Artigo principal

Quando houver artigo, ele é o registro aprofundado da pauta no site. O vídeo é unidade editorial independente: artigo é opcional para o episódio, mas pauta, pacote/dossiê e fontes verificadas são obrigatórios. O artigo deve conter:
1. resposta curta à pergunta central no início;
2. contexto e definição dos conceitos;
3. o que a pesquisa investigou;
4. resultados e limites da evidência;
5. implicações práticas proporcionais ao estudo;
6. o que não se pode concluir;
7. referências verificáveis;
8. autoria, datas e estado editorial.

Para pautas de tendência, distinguir claramente a alegação viral da evidência disponível. A tendência pode ser o gancho; a pesquisa é a base da explicação.

### 6. Adaptação por formato

Gerar apenas os formatos que agreguem valor. Cada peça aponta para o artigo quando ele existir e for pertinente, e o Short direciona ao site 2exlab.github.io e ao vídeo principal quando pertinente. Para audiovisual, aplicar [docs/audiovisual-editorial.md](audiovisual-editorial.md) e o fluxo canônico de `docs/youtube/`.

| Formato | Função | Adaptação |
| --- | --- | --- |
| Artigo do site | Referência aprofundada e busca orgânica | Contexto, evidências, limitações, referências e SEO |
| YouTube (vídeo) | Explicar uma ideia com narrativa | Roteiro autoral, exemplos cuidadosos, fontes na descrição |
| Shorts | Descoberta e uma ideia memorável | 1 Short derivado por episódio (1080×1920, legendas incorporadas curtas), autonomia editorial; uma pergunta, uma explicação e uma ressalva essencial; chamada ao site e ao vídeo principal |
| Podcast/Audio Overview | Formato futuro, fora do primeiro ciclo | Só retomar depois de validar o fluxo de vídeo no YouTube |
| Slides/carrossel | Síntese visual | Uma ideia por quadro, linguagem acessível e referências finais |

Não copiar o artigo integralmente para voz ou vídeo. Não criar volume repetitivo de vídeos com a mesma estrutura superficial. Não omitir ressalvas essenciais ao encurtar o conteúdo.

### 7. Esteira científica e pacote de episódio (histórico parcial — D-011)

> **Nota de vigência (D-028 reescrita, 15/12/2026):** a preparação científica abaixo (descoberta, seleção, verificação, dossiê e pacote) permanece válida. As referências ao NotebookLM como destino/produtor audiovisual são **históricas**: NotebookLM/Gemini Notebook é hoje apenas apoio opcional de pesquisa/roteiro, e a produção segue o padrão aprovado em `docs/youtube/`.

O trabalho de pesquisa, seleção, verificação, síntese e adaptação deve ser preparado pelo próprio pipeline do 2ex-lab. Não reduzir esta etapa a colar um prompt e pesquisar fontes manualmente.

#### Fluxo obrigatório

1. **Descoberta:** consultar Crossref, OpenAlex, PubMed e Europe PMC, respeitando disponibilidade, limites e condições de uso.
2. **Seleção e deduplicação:** agrupar registros equivalentes por DOI, PMID, PMCID, título normalizado e outros identificadores; priorizar relevância, qualidade metodológica, atualidade e acesso verificável.
3. **Verificação:** confirmar título, autores, periódico, data, DOI/URL, tipo de publicação, estado de revisão por pares, população, método, resultados, limitações, financiamento/conflitos e indicadores de acesso/licença na fonte. A leitura da publicação original é obrigatória; não inferir dados ausentes nem copiar conteúdo protegido.
4. **Dossiê científico:** organizar pergunta, método, população, resultados, limitações, o que se pode e não se pode concluir, referências completas e links persistentes. Distinguir evidência, interpretação e lacunas.
5. **Adaptação audiovisual:** gerar público, promessa editorial, pergunta central, arco narrativo, roteiro falado autoral, direção visual no padrão aprovado, termos a pronunciar (incl. "two ex lab"), dados que exigem visualização e ressalvas essenciais.
6. **Pacote de episódio:** gerar um único arquivo Markdown com metadados bibliográficos, identificadores, links para as fontes originais, proveniência e informações de licença somente quando verificadas, além do dossiê, brief, estrutura de artigo, roteiro de trabalho, prompt e direção visual. Conforme D-014, não copiar nem armazenar abstracts/resumos de terceiros ou textos integrais, mesmo quando abertos ou gratuitos. A leitura da fonte original e a síntese autoral com revisão humana continuam obrigatórias.
7. **Produção:** seguir `docs/youtube/WORKFLOW.md` (padrão A1+B4, legendas SRT separadas revisadas, Short derivado). NotebookLM, se usado, é apoio opcional de pesquisa/roteiro; Video Overview não é etapa de produção.
8. **Revisão:** verificar separadamente fidelidade científica, roteiro, narração, imagens, legendas, acessibilidade e metadados. Nenhuma publicação sem aprovação humana explícita.

#### Arquitetura e limites de integração

- Prioridade de implementação: esteira compartilhada de descoberta, deduplicação, verificação e geração de dossiês, reutilizável por artigos e vídeos.
- Componentes propostos a consolidar com o que já existe: `research-discovery`, `evidence-curation`, `video-dossier` e `github-actions`. Inspecionar a automação existente antes de criar componentes duplicados.
- A saída deve ser versionável e rastreável no GitHub, com fontes, datas de consulta, estado editorial e histórico de revisão.
- Ferramentas externas de apoio só com inclusão manual do pacote autoral; nenhuma automação de ingestão sem API oficial, gratuita e autorizada.
- Não usar robôs de navegador, extensões, scraping autenticado, endpoints privados ou APIs não oficiais. Não depender de serviços pagos, cartões, billing ou créditos que violem a política de custo zero.
- Não exigir que o fundador pesquise, copie, deduplique e organize manualmente cada fonte. Sua intervenção deve se concentrar na validação editorial e na revisão final.
- NotebookLM é apoio opcional de pesquisa/roteiro; nunca substitui as fontes científicas originais nem a verificação humana.
- A esteira prepara materiais; não aprova nem publica artigos ou vídeos automaticamente.

### 8. Afiliados e monetização

A análise comercial acontece somente depois de definido o conteúdo informativo. Perguntar: existe uma ferramenta, livro ou recurso diretamente útil para a necessidade discutida?

Recomendar somente quando:
- houver pertinência editorial demonstrável;
- a finalidade, público, limitações e custos forem explicados;
- privacidade, acessibilidade e adequação forem consideradas;
- houver alternativa gratuita, de baixo custo ou não digital quando viável;
- a comissão for identificada de forma clara junto à recomendação;
- URL, justificativa, relação comercial e data de verificação forem registradas.

Nunca sugerir compra como requisito para diagnóstico, tratamento, aprendizagem ou inclusão. Não prometer resultados clínicos ou educacionais. Não recomendar um produto apenas pela comissão. Se não houver opção realmente pertinente, não inserir afiliado.

O apoio voluntário via Pix pode ser apresentado de forma discreta e independente do acesso ao conteúdo. A monetização não deve interferir no resultado científico.

### 9. Revisão e aprovação humana

Checklist obrigatório antes da publicação:
- [ ] Fonte primária aberta e conferida.
- [ ] Tipo de estudo e revisão por pares identificados corretamente.
- [ ] Números, citações e conclusões conferidos na fonte.
- [ ] Associação não foi descrita como causalidade.
- [ ] Limitações e incertezas estão visíveis.
- [ ] Não há diagnóstico individual nem generalização indevida.
- [ ] SEO/GEO está natural e não distorce o conteúdo.
- [ ] Links, datas, autoria e metadados estão corretos.
- [ ] Recomendações comerciais, se houver, foram justificadas e identificadas.
- [ ] Roteiros, áudio, vídeo e slides foram revisados separadamente.
- [ ] Nome do revisor humano e data de revisão foram registrados.

Apenas uma pessoa revisora humana identificada pode aprovar o artigo. A revisão assistida por IA não satisfaz esse requisito.

### 10. Publicação e acompanhamento

Publicar cada formato quando estiver pronto e autorizado; quando houver artigo, manter ligação clara com ele. Vídeo não depende de artigo prévio.

Registrar data, URL, formato, estado e revisão. Acompanhar, quando houver dados disponíveis sem custo: impressões, cliques, consultas de busca, visualizações, retenção e cliques de afiliados. Usar esses dados para melhorar utilidade e clareza, não para pressionar conteúdo sensacionalista.

## Estados editoriais recomendados

- `discovered`: pauta registrada.
- `metadata-checked`: metadados e fonte conferidos.
- `synthesis-draft`: dossiê e síntese em preparação.
- `in-review`: aguardando revisão humana.
- `approved`: revisão humana concluída e documentada.
- `published`: artigo publicado.
- `correction-needed`: requer correção ou atualização.

Os estados existentes no schema de conteúdo devem continuar sendo a referência para artigos. Roteiros e peças derivadas podem permanecer como materiais de trabalho até existir um fluxo técnico específico.

## Pacote mínimo de entrega por pauta

Cada pauta aprovada para produção deve gerar um único pacote de trabalho contendo:
1. dossiê científico;
2. decisão editorial e público;
3. palavra-chave principal e termos long-tail;
4. título, descrição, slug e estrutura do artigo;
5. artigo em rascunho com referências;
6. roteiros/adaptações dos formatos escolhidos;
7. decisão fundamentada sobre afiliados (incluindo “nenhum produto recomendado” quando for o caso);
8. checklist de revisão humana;
9. links de publicação após aprovação.

## Regra de economia de tempo

O responsável pelo projeto deve concentrar sua participação em decisões de alto valor: selecionar/validar a pauta, revisar o pacote final e aprovar publicação. Não exigir produção manual de cada formato quando uma adaptação editorial puder ser preparada em conjunto. Não criar tarefas diárias nem obrigações de publicação frequente.

## Calendário inicial de publicação e engajamento

A frequência deve ser regular e sustentável, sem transformar o projeto em uma obrigação diária. Começar com um ciclo experimental de quatro semanas, priorizando a conclusão de um primeiro vídeo principal no YouTube. Só depois de validar qualidade e esforço, derivar Shorts:

| Canal/formato | Frequência inicial | Papel |
| --- | --- | --- |
| YouTube Shorts | 1 por episódio | Descoberta, alcance e entrada de novos públicos |
| YouTube — episódio principal | 1 a cada 15 dias | Aprofundamento e construção de audiência |
| Site — artigo científico | Até 1 por semana, somente com pauta validada | Referência aprofundada, SEO e GEO |

### Reaproveitamento sem duplicação mecânica

- Cada episódio origina 1 Short derivado, com autonomia editorial.
- O vídeo completo permanece no YouTube; o artigo do site aprofunda fontes, método, limites e referências.
- Cada Short precisa entregar uma ideia completa, não apenas funcionar como anúncio do episódio.
- Não publicar artigo só para cumprir calendário quando não houver evidência ou pauta suficientemente relevante.

### Revisão após quatro semanas

Avaliar:
- visualizações e retenção dos Shorts;
- impressões, taxa de cliques e tempo de exibição dos episódios no YouTube;
- tráfego orgânico e consultas de busca dos artigos;
- tempo real de produção e esforço necessário para manter o ritmo.

Se o calendário gerar sobrecarga, reduzir a frequência antes de comprometer qualidade ou continuidade. Se houver capacidade e sinais positivos, ajustar gradualmente. Não tratar frequência isolada como garantia de alcance ou monetização.

### Etapa futura: podcast e Spotify

A distribuição em áudio e o Spotify ficam explicitamente fora do primeiro ciclo. Só retomar depois que o fluxo vigente do canal (`docs/youtube/`) estiver sustentável. Não criar contas, feeds RSS ou integrações de podcast nesta etapa.

## Princípio transversal — ciência em diálogo com tecnologia (D-012)

Em qualquer formato, pergunte se existe uma conexão pertinente entre a evidência científica e uma possibilidade tecnológica que ajude a responder a uma necessidade real. Se não houver conexão relevante, não a invente. Quando houver, contextualize UX, acessibilidade, tecnologias assistivas, ferramentas digitais ou IA como suporte possível — nunca como solução universal ou promoção.

Toda análise ou recomendação deve:
- identificar a necessidade e o público/contexto a que se refere;
- dizer o que a evidência demonstra e o que ainda não demonstra;
- distinguir usabilidade, utilidade percebida, eficácia técnica, impacto funcional e eficácia clínica;
- informar limitações, riscos, privacidade, segurança, custo total e alternativas não digitais;
- preservar autonomia, escolha e participação das pessoas;
- separar explicitamente evidência, interpretação editorial, experiência profissional, relato, hipótese e opinião.

A experiência do fundador em UX, gestão de sistemas e tecnologia pode enriquecer a análise de concepção, usabilidade, acessibilidade e adoção de soluções. Identificá-la como perspectiva profissional aplicada, sem apresentá-la como evidência científica ou autoridade clínica. Não inventar credenciais. A IA pode apoiar pesquisa, organização, comunicação e acessibilidade, com transparência e supervisão humana.

O tom deve ser útil e não invasivo: indicar recursos quando forem pertinentes, explicar para quem podem servir e permitir que a pessoa decida, sem pressão comercial ou promessa exagerada.

## 11. Operação audiovisual e publicação no YouTube — histórico (D-015 e seguintes)

> **Nota de vigência (D-028 reescrita, 15/12/2026):** as subseções 11.1–11.9 e a seção 12 são **registro histórico** de decisões anteriores (incl. a exigência de artigo prévio e os papéis antigos de ferramentas). Não usar como procedimento vigente; o fluxo atual está em `docs/youtube/` e resumido na seção 11.10. Registros de execução (ex.: 11.5) permanecem como histórico factual.

### 11.1 Fonte editorial única

- O site 2ex-lab é a fonte editorial canônica. O YouTube é apenas um canal de distribuição de adaptações.
- Todo vídeo ou Short deve estar vinculado a **um artigo específico, já publicado no site**, que originou aquela peça.
- A página inicial do site não substitui o endereço do artigo.
- Não presumir vínculo entre um arquivo, número de renderização ou vídeo e um artigo. A associação precisa estar registrada e verificada.
- Se não for possível identificar o artigo de origem, interromper a preparação dos metadados e registrar a pendência. Não inventar pauta, título, descrição, palavras-chave ou URL.

### 11.2 Metadados derivados do artigo

Preparar título, descrição, palavras-chave/tags e demais metadados exclusivamente a partir do artigo correspondente e de seu pacote SEO/GEO aprovado.

- O título do vídeo deve ser uma adaptação fiel da promessa editorial do artigo, sem criar uma nova pauta.
- A descrição do YouTube deve conter somente o link interno para o artigo correspondente no domínio oficial do 2ex-lab, além do texto autoral necessário para contextualizar o vídeo. Não acrescentar links externos, links de afiliados, referências científicas externas ou links genéricos para a homepage.
- As fontes científicas, DOI, referências bibliográficas e informações de licença/direitos autorais verificadas ficam organizadas no artigo do site, não duplicadas como links externos na descrição do YouTube.
- Tags e palavras-chave devem derivar dos termos e entidades do pacote SEO/GEO do artigo; não criar uma lista independente para o YouTube.
- Não afirmar que o vídeo possui artigo correspondente até conferir a URL publicada e seu conteúdo.
- Antes de qualquer alteração, apresentar o pacote completo de metadados para revisão humana. Só gravar alterações depois de aprovação explícita.

### 11.3 Geração, transferência e publicação

- Preservar integralmente o fluxo HyperFrames já validado: templates, composição, identidade visual, renderização e etapas aprovadas não devem ser alterados para resolver problemas de transferência.
- O arquivo final de vídeo deve ser transferido para o YouTube sem serviços pagos, cobrança por uso, cartões ou créditos pagos.
- Padrão operacional escolhido em 05/12/2026: simplificar revisão e publicação usando o YouTube Studio diretamente, sem depender do vidIQ. Não introduzir OAuth, Colab, Vercel, integrações não oficiais ou ferramentas adicionais sem necessidade comprovada.
- A transferência direta do MP4 do fluxo HyperFrames para o YouTube Studio ainda deve ser tratada como etapa técnica a validar até que o procedimento seja executado com sucesso e registrado. Não declarar uma integração automática que não tenha sido testada.
- O vídeo deve permanecer **Privado** durante a revisão. Não usar “Não listado” como padrão e não alterar a privacidade para público sem aprovação explícita.
- Não publicar automaticamente. O responsável revisa o vídeo no YouTube e aprova separadamente qualquer mudança de visibilidade.
- O uso anterior do vidIQ no envio do vídeo 2042 é um registro histórico de execução, não autorização para manter o vidIQ como dependência da esteira futura.

### 11.4 Registro obrigatório por vídeo

Manter um registro único por peça audiovisual com os seguintes campos:

| Campo | Regra |
| --- | --- |
| Identificador interno | Nome/ID do arquivo renderizado, sem tratá-lo como pauta |
| Artigo de origem | URL exata do artigo publicado no 2ex-lab |
| Versão do artigo | Commit/versão ou data de atualização consultada |
| Arquivo final | Nome do MP4 e confirmação de renderização |
| Ferramenta de geração | HyperFrames e referência da sessão, quando disponível |
| Transferência | Método realmente utilizado e estado do teste |
| URL do YouTube | Link confirmado pelo YouTube |
| Privacidade | Privado durante revisão; mudança exige aprovação |
| Metadados | Título, descrição e tags derivados do artigo |
| Revisão | Estado da conferência de conteúdo, vídeo e metadados |
| Aprovação | Aprovação humana explícita e data |
| Publicação | Estado, data e URL final |

Não preencher campos desconhecidos com suposições. Marcar como “pendente de verificação” e não avançar etapas que dependam deles.

### 11.5 Registro de execução — vídeo 2042

- Arquivo: `2042.mp4`.
- Vídeo no YouTube: https://www.youtube.com/watch?v=N5XyfGukbpw
- YouTube Studio: https://studio.youtube.com/video/N5XyfGukbpw/edit
- Estado confirmado: **Privado**, para revisão.
- Geração: HyperFrames; preservar a produção já validada.
- Transferência histórica: o envio foi concluído via vidIQ. Essa execução não altera a decisão posterior de simplificar a esteira futura usando o YouTube Studio diretamente.
- Artigo específico de origem: **pendente de identificação e confirmação**. Não associar o vídeo a qualquer artigo por inferência.
- Título, descrição e tags definitivos derivados do artigo: **pendentes**. Não modificar os metadados atuais antes de localizar o artigo e apresentar o pacote para aprovação.
- Não alterar a privacidade nem publicar publicamente sem nova aprovação explícita.

### 11.6 Regra de continuidade e prevenção de retrabalho

Ao retomar qualquer tarefa do 2ex-lab, consultar primeiro este documento e os registros do GitHub antes de perguntar ao responsável ou repetir etapas. Reutilizar decisões, URLs, IDs, resultados de testes e aprovações já documentados. Solicitar ao responsável somente a informação realmente ausente e impossível de recuperar; nunca pedir que repita dados já registrados.

A sequência padrão é: **artigo publicado identificado → pacote derivado de metadados → revisão/aprovação humana → render HyperFrames preservado → transferência para YouTube Studio → revisão privada → aprovação explícita de publicação**. Se uma etapa falhar, corrigir apenas essa etapa, sem reiniciar ou alterar partes já validadas.

### 11.7 Novo teste de ponta a ponta — Episódio 01 (05/12/2026)

- Reinício seguro a partir de artigo publicado no site, sem reutilizar nem modificar o vídeo 2042.
- Artigo selecionado: “Altas habilidades e dificuldades de aprendizagem: o que uma pesquisa recente acrescenta ao debate sobre 2e”.
- URL canônica: https://2exlab.github.io/pesquisas/altas-habilidades-dificuldades-aprendizagem-2e/
- Arquivo de origem: `src/content/pesquisas/altas-habilidades-dificuldades-aprendizagem-2e.md`.
- Estado editorial verificado no repositório: `published`; revisão humana registrada em 2026-12-03.
- Pacote de produção criado em `docs/production-packages/episodio-01-altas-habilidades-aprendizagem-2e.md`.
- O pacote contém enquadramento, roteiro falado, storyboard/direção visual, acessibilidade, metadados derivados do artigo e checklist de revisão.
- Ressalvas científicas obrigatórias preservadas: estudo realizado na França; 301 crianças de 7 a 16 anos; divergências relatadas entre tabela e texto; análise de limiares exploratória; necessidade de replicação; não constitui critério diagnóstico nem pode ser aplicado diretamente ao Brasil.
- Título, descrição e tags do YouTube estão apenas propostos no pacote; não foram gravados no YouTube.
- Sessão HyperFrames de referência: https://hyperframes.studio/mcp-sessions/1dc087a4-fd89-4aa8-bcf5-32c5c4bc2314.
- Estado: seleção, roteiro e pacote preparados; renderização/MP4, transferência para YouTube Studio e revisão privada ainda pendentes.
- Limite operacional: não há, nesta sessão, uma ação HyperFrames conectada que permita executar o render diretamente. Não substituir por ferramenta paga, não alterar templates e não alegar que o MP4 foi gerado. Retomar pela sessão HyperFrames e pelo pacote versionado acima.
- Segurança: qualquer transferência para YouTube deve iniciar como **Privado**; publicação pública depende de aprovação explícita posterior.


### 11.8 Fluxo audiovisual simplificado — registro histórico (05/12/2026; substituído pela D-021 em 06/12/2026)

**Estado:** histórico; não usar como sequência operacional para novos episódios. O fluxo vigente é o de `docs/youtube/` (D-028 reescrita), resumido na seção 11.10.

Esta decisão substitui, para os próximos episódios, as tentativas de integração direta com HyperFrames, ReelSDK, automação de renderização e transferência automatizada. Os registros anteriores permanecem como histórico; não são etapas obrigatórias do fluxo atual.

**Fluxo aprovado:**

1. **Editorial 2ex-lab prepara o pacote:** pesquisa e evidências verificadas; limites e ressalvas; roteiro; orientação visual; instruções para o Gemini Notebook/NotebookLM; referência ao artigo publicado; e diretrizes editoriais para metadados. Aplicar a política científica vigente: registrar metadados, links e licenças verificadas, sem copiar abstracts ou textos integrais protegidos.
2. **Produção no Gemini Notebook (NotebookLM):** o responsável pelo projeto envia o pacote como fonte e gera o vídeo usando os recursos disponíveis na própria ferramenta. Não criar integração, API ou automação adicional.
3. **Revisão humana:** o responsável assiste ao vídeo completo e confere fidelidade científica, roteiro, narração, imagens, legendas, acessibilidade, clareza e presença das ressalvas. Corrigir ou regenerar antes de publicar quando necessário.
4. **Publicação manual:** após a revisão, o responsável envia e publica o vídeo pelo YouTube Studio. Não há publicação automática nem transferência automatizada. A decisão de visibilidade é feita pelo responsável no momento da publicação.
5. **SEO e descoberta no YouTube com vidIQ:** depois que o vídeo estiver no YouTube, usar o vidIQ para analisar e otimizar título, descrição, tags, palavras-chave e demais recursos disponíveis no plano gratuito. As recomendações devem obedecer ao pacote editorial aprovado e apontar para o artigo específico de origem.
6. **GEO e consistência editorial:** usar as orientações do pacote editorial e do artigo como fonte de entidades, conceitos, contexto e referências. O vidIQ pode apoiar a descoberta e a otimização dos metadados disponíveis, mas não substitui a estrutura GEO do site, a fonte científica nem a validação editorial. Não prometer posicionamento em buscadores ou citações por sistemas de IA.

**Guardrails obrigatórios:**
- Investimento financeiro permanece em R$ 0: não comprar créditos, não ativar planos pagos, não cadastrar cartão e não usar recursos que impliquem cobrança.
- Não enviar ao Gemini Notebook arquivos internos, dados pessoais ou materiais de terceiros além do que a política de direitos autorais permite. Preferir o pacote editorial aprovado e fontes públicas verificadas.
- O vidIQ não pode alterar conclusões, ressalvas, escopo, promessa editorial ou vínculo com o artigo. Se uma recomendação exigir mudança substantiva, devolver ao editorial para revisão.
- Nenhum título, descrição ou tag pode inventar resultados, causalidade, diagnóstico, generalização ou promessa que o artigo não sustente.
- O artigo publicado continua sendo a fonte canônica; cada vídeo deve apontar para seu URL exato.
- A revisão humana acontece antes da publicação. O vidIQ atua depois, na otimização de descoberta, sem substituir essa revisão.
- HyperFrames permanece preservado como trabalho já validado e pode ser retomado somente se houver uma necessidade concreta e uma decisão posterior. ReelSDK fica como experimento não adotado; não integrar nem enviar conteúdo a ele por padrão.
- Não criar tarefas extras, automações, contas ou integrações enquanto o fluxo manual simples estiver funcionando.

**Responsabilidades resumidas:** editorial prepara e define as regras; responsável pelo projeto gera no Gemini Notebook, revisa e publica no YouTube; vidIQ otimiza a descoberta e os metadados dentro das regras editoriais e do orçamento zero.


### 11.9 Fluxo audiovisual histórico — Gemini Notebook, YouTube privado e vidIQ (D-021, 06/12/2026; substituído pela D-028 reescrita)

Registro histórico da ordem operacional da época; não executar por esta seção.

1. **Pacote editorial:** a esteira científica prepara o pacote completo: pergunta e público; dossiê e fontes verificadas; afirmações rastreáveis; roteiro falado; estrutura narrativa; direção de arte; storyboard/instruções visuais; acessibilidade; artigo canônico de origem; e orientações para SEO/GEO e metadados. Aplicar D-014: somente metadados, links e licenças verificadas; não copiar abstracts/resumos nem textos integrais de terceiros.
2. **Geração no Gemini Notebook:** o fundador adiciona o pacote e as fontes permitidas ao Gemini Notebook/NotebookLM e gera o vídeo na própria interface. O formato pode ser um vídeo principal ou documentário mais longo; não limitar a produção a Shorts. A duração deve decorrer da necessidade editorial, sem preenchimento artificial.
3. **Direção de arte:** preservar integralmente a direção de arte aprovada do 2ex-lab, conforme guias vigentes e pacote específico. Manter identidade, continuidade entre cenas, hierarquia, legibilidade, acessibilidade e tom editorial. Não aceitar uma estética padrão do gerador que descaracterize o projeto.
4. **Envio privado para avaliação:** após exportar o vídeo, o fundador faz o upload manual pelo YouTube Studio e define a visibilidade como **Privado**, sem agendamento. O vidIQ não é o uploader e não substitui o YouTube Studio. Registrar o link privado para revisão.
5. **Avaliação humana inicial:** assistir ao vídeo completo e avaliar fidelidade científica, narrativa, narração, imagens, legendas, acessibilidade, direitos, créditos e consistência com o pacote. Se necessário, corrigir ou regenerar o vídeo antes de avançar.
6. **Otimização posterior com vidIQ:** somente depois do envio privado e da avaliação inicial, usar o vidIQ para pesquisar e ajustar título, descrição, tags, palavras-chave e demais metadados disponíveis no plano gratuito. As sugestões devem permanecer subordinadas ao artigo, às fontes e às orientações editoriais. Não prometer resultados de SEO/GEO nem transformar métricas de ferramenta em evidência científica.
7. **Links e monetização contextual:** incluir URL exata do artigo de origem e fontes relevantes. Links de afiliados podem ser incluídos na descrição somente quando houver pertinência editorial e utilidade real para a audiência, com identificação clara da relação comercial. Não inserir recomendações artificiais nem permitir que comissão determine pauta, conclusão ou destaque.
8. **Conferência final e autorização:** revisar novamente título, descrição, tags, metadados, links, disclosures e thumbnail. O vídeo permanece privado até aprovação explícita do fundador para publicação ou agendamento. Avaliação privada, otimização pelo vidIQ e aprovação editorial não equivalem, isoladamente, à autorização de publicação.

**Limites operacionais:** investimento financeiro zero; usar somente recursos gratuitos já disponíveis; não configurar OAuth, sincronização por API, upload automatizado, Vercel ou novas integrações para este fluxo. Não copiar conteúdo científico protegido para o NotebookLM. Se a ferramenta não preservar a direção de arte ou não produzir qualidade suficiente, ajustar o pacote ou regenerar; não alterar a identidade do projeto para acomodar a ferramenta.

**Responsabilidades:** a esteira editorial pesquisa, estrutura e define limites; o fundador gera, envia como privado e avalia; vidIQ otimiza metadados após a avaliação inicial; o fundador confere a versão final e autoriza ou não a publicação.


## 12. Precedência operacional do YouTube — histórico (D-025, 2026-12-14; substituída no ponto do upload pela D-028 reescrita)

Registro histórico: à época, documentou-se o vidIQ como responsável pelo upload. Isso não se comprovou na operação de 14–15/12/2026; o método verificado de upload/agendamento é o YouTube Studio, e o vidIQ apoia pesquisa, SEO, títulos, metadados e analytics. Para a execução vigente, consultar `docs/youtube/`.

### 11.10 Fluxo audiovisual vigente — resumo e apontamento (D-028 reescrita, 15/12/2026)

O fluxo canônico e detalhado está em `docs/youtube/` (README, EDITORIAL_RULES, WORKFLOW, PLAYLISTS e modelos). Este resumo não o substitui; em divergência, prevalece `docs/youtube/`.

1. **Independência editorial:** vídeo independente de artigo (artigo opcional); pauta, pacote/dossiê de evidências e fontes verificadas obrigatórios. D-014 permanece: não importar abstracts/resumos, PDFs ou textos integrais de terceiros em ferramentas de apoio.
2. **Produção no padrão aprovado:** vozes A1 (quentes/lentas), espectro em camadas B4 reativo à narração, fundo preto, "2ex-lab" e título no topo (título longo em duas linhas), 2560×1440, legendas SRT separadas revisadas, pronúncia "two ex lab", áudio ~-14 LUFS, audiocast minimalista, vídeo principal abaixo de 15 minutos.
3. **Short:** 1 Short derivado por episódio (1080×1920, legendas incorporadas curtas), com autonomia editorial, direcionando ao site 2exlab.github.io e ao vídeo principal quando pertinente.
4. **Ferramentas:** NotebookLM/Gemini Notebook é apoio opcional de pesquisa/roteiro, não produtor canônico. BiepBop é experimental, não obrigatório nem validado. vidIQ apoia pesquisa, SEO, títulos, metadados e analytics; upload/publicação pelo vidIQ é capacidade alegada e não comprovada, pendente de teste controlado — não é fluxo disponível.
5. **Revisão e upload:** o fundador revisa o arquivo completo; upload inicial **Privado pelo YouTube Studio** (sem outro padrão de visibilidade inicial), com conferência de metadados, legendas e playlist. Descrição inclui (D-026): "Apoie voluntariamente o 2ex-lab: https://2exlab.github.io/sobre/#apoie".
6. **Publicação/agendamento:** somente após revisão e autorização explícita da versão exata, pelo YouTube Studio. Retirar do ar = tornar Privado, nunca excluir. Comentários só com aprovação do fundador.

## Perspectiva profissional transversal do fundador (D-029)

Em todas as etapas e formatos, considerar — quando pertinente, sem forçar — a perspectiva de Sistemas, UX e Neurodiversidade do fundador (Gestor de Sistemas e UX Sênior): formular o problema sob a perspectiva de sistemas e experiência humana, identificar barreiras de interfaces/processos/serviços/ambientes e conectar evidências a questões de projeto. Pergunta orientadora: "O sistema foi projetado considerando a variabilidade humana ou espera que todas as pessoas se adaptem a ele?" No dossiê, no pacote e na revisão, classificar cada afirmação como evidência científica, análise profissional, experiência vivida ou hipótese/proposta. Documento canônico: `docs/founder-professional-positioning.md`.

## Atualização D-031 — pipeline research-first

A origem da pauta é a investigação (Research Engine → dossiê), não o calendário de nenhum canal. O blog é a biblioteca central; o YouTube distribui investigações selecionadas conforme a D-030; artigo não é requisito para vídeo e vídeo não é requisito para artigo. A triagem considera os quatro domínios de pesquisa e suas interseções (`docs/research-engine.md`), com os critérios de priorização da D-031. Formatos possíveis incluem artigo, análise técnica, guia evergreen, glossário, investigação multidisciplinar, episódio, Short, atualização de conteúdo existente ou nenhuma publicação. Revisão humana e aprovação do fundador permanecem obrigatórias antes de qualquer publicação.
