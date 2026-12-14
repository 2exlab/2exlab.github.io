# Fluxo editorial multiplataforma — 2ex-lab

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

O artigo é o registro aprofundado e canônico da pauta. Deve conter:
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

Gerar apenas os formatos que agreguem valor. Cada peça deve apontar para o artigo principal quando pertinente; vídeo pode ser uma unidade editorial independente, desde que tenha pacote/dossiê e fontes rastreáveis. Para audiovisual, aplicar integralmente os critérios de pergunta central, público, narrativa autoral, linguagem visual, acessibilidade e revisão em [docs/audiovisual-editorial.md](audiovisual-editorial.md).

| Formato | Função | Adaptação |
| --- | --- | --- |
| Artigo do site | Referência aprofundada e busca orgânica | Contexto, evidências, limitações, referências e SEO |
| YouTube (vídeo) | Explicar uma ideia com narrativa | Roteiro autoral, exemplos cuidadosos, fontes na descrição |
| Shorts | Descoberta e uma ideia memorável | Uma pergunta, uma explicação e uma ressalva essencial; chamada para aprofundar |
| Podcast/Audio Overview | Formato futuro, fora do primeiro ciclo | Só retomar depois de validar o fluxo de vídeo no YouTube |
| Slides/carrossel | Síntese visual | Uma ideia por quadro, linguagem acessível e referências finais |

Não copiar o artigo integralmente para voz ou vídeo. Não criar volume repetitivo de vídeos com a mesma estrutura superficial. Não omitir ressalvas essenciais ao encurtar o conteúdo.

### 7. Esteira científica integrada ao NotebookLM — requisito inegociável (D-011)

O NotebookLM é o destino de produção audiovisual, mas o trabalho de pesquisa, seleção, verificação, síntese e adaptação deve ser preparado pelo próprio pipeline do 2ex-lab. Não reduzir esta etapa a colar um prompt e pesquisar fontes manualmente.

#### Fluxo obrigatório

1. **Descoberta:** consultar Crossref, OpenAlex, PubMed e Europe PMC, respeitando disponibilidade, limites e condições de uso.
2. **Seleção e deduplicação:** agrupar registros equivalentes por DOI, PMID, PMCID, título normalizado e outros identificadores; priorizar relevância, qualidade metodológica, atualidade e acesso verificável.
3. **Verificação:** confirmar título, autores, periódico, data, DOI/URL, tipo de publicação, estado de revisão por pares, população, método, resultados, limitações, financiamento/conflitos e indicadores de acesso/licença na fonte. A leitura da publicação original é obrigatória; não inferir dados ausentes nem copiar conteúdo protegido.
4. **Dossiê científico:** organizar pergunta, método, população, resultados, limitações, o que se pode e não se pode concluir, referências completas e links persistentes. Distinguir evidência, interpretação e lacunas.
5. **Adaptação audiovisual:** gerar público, promessa editorial, pergunta central, arco narrativo, roteiro falado autoral, instruções para NotebookLM e BiepBop, direção visual/storyboard, termos a pronunciar, dados que exigem visualização e ressalvas essenciais. Não exigir artigo do site como pré-condição.
6. **Pacote de episódio:** gerar um único arquivo Markdown com metadados bibliográficos, identificadores, links para as fontes originais, proveniência e informações de licença somente quando verificadas, além do dossiê, brief, roteiro, direção visual, acessibilidade e metadados. A estrutura de artigo é opcional e só aparece quando o formato artigo tiver sido selecionado. Conforme D-014, não copiar nem armazenar abstracts/resumos de terceiros ou textos integrais, mesmo quando abertos ou gratuitos. A leitura das fontes originais e a síntese autoral com revisão humana continuam obrigatórias. O pacote deve possuir um único link para reduzir a inclusão manual no NotebookLM a uma ação simples.
7. **NotebookLM:** adicionar manualmente o pacote editorial e gerar áudio/narração. Não presumir sincronização do site nem importar abstracts/resumos, PDFs ou textos integrais de terceiros.
8. **BiepBop e revisão:** transformar a narração em MP4 preservando a linguagem minimalista aprovada; verificar separadamente fidelidade científica, áudio, vídeo, ritmo, legendas, acessibilidade e metadados. Nenhuma publicação sem aprovação humana explícita.

#### Arquitetura e limites de integração

- Prioridade de implementação: esteira compartilhada de descoberta, deduplicação, verificação e geração de dossiês, reutilizável por artigos e vídeos; depois, adaptador de pacote por episódio para NotebookLM.
- Componentes propostos a consolidar com o que já existe: `research-discovery`, `evidence-curation`, `video-dossier` e `github-actions`. Inspecionar a automação existente antes de criar componentes duplicados.
- A saída deve ser versionável e rastreável no GitHub, com fontes, datas de consulta, estado editorial e histórico de revisão.
- Para NotebookLM pessoal, a entrega por um único link/página é o caminho operacional previsto enquanto não houver API oficial adequada. A inclusão direta só pode ser automatizada por API oficial, gratuita e autorizada.
- Não usar robôs de navegador, extensões, scraping autenticado, endpoints privados ou APIs não oficiais. Não depender de serviços pagos, cartões, billing ou créditos que violem a política de custo zero.
- Não exigir que o fundador pesquise, copie, deduplique e organize manualmente cada fonte. Sua intervenção deve se concentrar na validação editorial e na revisão final.
- NotebookLM é ferramenta de síntese/produção; nunca substitui as fontes científicas originais nem a verificação humana.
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

Publicar cada formato quando estiver revisado e aprovado, sem dependência de outro formato. O artigo e o vídeo podem nascer da mesma pauta/dossiê, mas nenhum precisa aguardar a publicação do outro. Quando ambos existirem e forem diretamente relacionados, fazer a ligação cruzada.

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
| YouTube Shorts | 2 por semana | Descoberta, alcance e entrada de novos públicos |
| YouTube — episódio principal | 1 a cada 15 dias | Aprofundamento e construção de audiência |
| Site — artigo científico | Até 1 por semana, somente com pauta validada | Referência aprofundada, SEO e GEO |

### Reaproveitamento sem duplicação mecânica

- Um episódio principal pode originar dois ou três Shorts com perguntas e conclusões distintas.
- O vídeo completo permanece no YouTube; artigo do site, quando existir, aprofunda fontes, método, limites e referências.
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

A distribuição em áudio e o Spotify ficam explicitamente fora do primeiro ciclo. Só retomar depois que o fluxo pacote editorial → NotebookLM → BiepBop → YouTube estiver validado, publicado e sustentável. Não criar contas, feeds RSS ou integrações de podcast nesta etapa.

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

## 11. Operação audiovisual e publicação no YouTube — histórico D-015 (substituída pela D-025)

**Estado:** a regra D-015 foi substituída pela D-025 em 2026-12-13 para novos vídeos. O artigo do site deixou de ser requisito; upload e publicação passam a seguir o fluxo vidIQ após aprovação explícita no chat. As subseções históricas 11.1–11.3 foram preservadas no histórico do Git; os critérios atuais estão na seção 11.10.

### 11.4 Registro obrigatório por vídeo

Manter um registro único por peça audiovisual com os seguintes campos:

| Campo | Regra |
| --- | --- |
| Identificador interno | Nome/ID do arquivo renderizado, sem tratá-lo como pauta |
| Artigo relacionado (opcional) | URL exata, somente se existir e for diretamente pertinente; caso contrário, “não se aplica” |
| Pacote/dossiê editorial | Caminho/versão do pacote e estado da revisão das fontes |
| Arquivo final | Nome do MP4 e confirmação de renderização |
| Ferramentas de produção | NotebookLM (áudio/narração) e BiepBop (MP4), com versão/registro quando disponível |
| Transferência | Método realmente utilizado e estado do teste |
| URL do YouTube | Link confirmado pelo YouTube |
| Privacidade | Escolha explícita no rascunho (Privado/Público); visibilidade pública somente após aprovação da versão exata |
| Metadados | Título, descrição e tags derivados do pacote/dossiê; artigo é opcional |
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

A sequência padrão anterior foi substituída pela D-025. Para novos vídeos, seguir a seção 11.10: pauta/dossiê independente de artigo → NotebookLM → BiepBop → revisão integral → rascunho vidIQ → aprovação exata no chat → publicação vidIQ.

### 11.7 Registro histórico — teste de ponta a ponta do Episódio 01 (05/12/2026; fluxo substituído pela D-025)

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

**Estado:** histórico; não usar como sequência operacional para novos episódios. A decisão vigente é a seção 11.9.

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


### 11.9 Fluxo audiovisual anterior — Gemini Notebook e YouTube privado (D-021, 06/12/2026; substituído pela D-025)

**Estado:** registro histórico. A execução de novos episódios deve seguir exclusivamente a seção 11.10 (D-025).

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

### 11.10 Fluxo audiovisual vigente — NotebookLM → BiepBop → vidIQ (D-025, 13/12/2026)

1. **Pauta e pacote editorial:** registrar pergunta central, público, promessa, pilar, fontes originais, dossiê de evidências, afirmações rastreáveis, limitações, roteiro/narração, direção visual, acessibilidade e metadados. O vídeo não depende de artigo publicado. Se houver artigo relacionado, incluir a URL exata como link opcional.
2. **Pesquisa e direitos:** verificar as fontes originais, tipo de estudo, população, método, resultados, limitações, correções/retratações e conflitos quando disponíveis. Aplicar D-014: não copiar nem enviar abstracts/resumos, PDFs ou textos integrais de terceiros; usar pacote autoral, metadados e links para leitura humana.
3. **Áudio/narração no NotebookLM:** inserir manualmente o pacote autoral e usar como fontes somente artigos já publicados no domínio do 2ex-lab. DOI e links externos citados nos artigos são referências para verificação humana, não fontes para importação direta. Não importar abstracts/resumos, PDFs ou textos integrais de terceiros. NotebookLM é ferramenta de produção, não autoridade científica. Conferir pronúncia, números, siglas, nomes, ressalvas e fidelidade ao roteiro.
4. **MP4 no BiepBop:** importar a narração e gerar o vídeo. Preservar o minimalismo editorial aprovado: conteúdo protagonista, composição arejada, poucos elementos intencionais, ritmo confortável e legibilidade móvel. Não adicionar ilustrações, gráficos, cortes ou animações apenas para preencher a tela. Waveform é opcional.
5. **Revisão humana integral:** o fundador assiste/ouve o vídeo completo. Verificar fidelidade científica, clareza, narração, visual, sincronização, legendas, acessibilidade, direitos e ausência de extrapolações. Corrigir antes de avançar. A aprovação do vídeo nesta etapa não aprova automaticamente título, descrição, tags, thumbnail ou visibilidade.
6. **Importação e rascunho no vidIQ:** usar o seletor de arquivo do vidIQ para importar o MP4 e obter o identificador de mídia. Criar um único rascunho para o destino YouTube `@2exlab`, com título, descrição, até 30 tags (limite conjunto de 500 caracteres), categoria, thumbnail se houver e visibilidade padrão **Não listado (`unlisted`)**. Esta é a regra permanente para todo vídeo novo. Só alterar para Público após autorização explícita posterior do fundador para a versão exata; Privado apenas quando solicitado expressamente. O rascunho não publica o vídeo.
7. **Metadados e links:** derivar título, descrição e tags do pacote/dossiê, da pergunta e da intenção de busca, sem clickbait. Incluir links para fontes originais e, quando existir, artigo do 2ex-lab diretamente relacionado. Não criar URL ou artigo fictício. Afiliados somente se pertinentes e claramente identificados.
8. **Gate de aprovação no chat:** apresentar a versão exata, incluindo canal, vídeo/arquivo, título, descrição integral, tags, thumbnail, privacidade e eventual agendamento. Aguardar aprovação explícita dessa versão. Qualquer mudança material exige nova aprovação.
9. **Publicação:** somente após aprovação explícita, usar `vidiq_social_post_publish` no mesmo rascunho e revisão aprovados. Conferir o estado retornado e compartilhar o link confirmado. Se vidIQ exigir verificação adicional, pausar e solicitar a conclusão do passo apresentado; retomar a mesma publicação aprovada.
10. **Custo e limites:** importação, rascunho e publicação YouTube pelo fluxo descrito não consomem créditos vidIQ; manter o escopo apenas em YouTube. A atualização de metadados de vídeo já existente via `vidiq_update_video` consome 5 créditos por chamada e exige autorização específica. Vídeos acima de 15 minutos exigem canal verificado no YouTube; se houver recusa, orientar a verificação em vez de editar a duração para contornar o limite.

**Responsabilidades:** a esteira prepara e rastreia evidências e pacote; NotebookLM produz a narração; BiepBop gera o MP4; o fundador revisa o vídeo e aprova a versão final de publicação; vidIQ executa o rascunho e a publicação autorizada.

