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

Gerar apenas os formatos que agreguem valor. Cada peça deve apontar para o artigo principal quando pertinente. Para audiovisual, aplicar integralmente os critérios de pergunta central, público, narrativa autoral, linguagem visual, acessibilidade e revisão em [docs/audiovisual-editorial.md](audiovisual-editorial.md).

| Formato | Função | Adaptação |
| --- | --- | --- |
| Artigo do site | Referência aprofundada e busca orgânica | Contexto, evidências, limitações, referências e SEO |
| YouTube (vídeo) | Explicar uma ideia com narrativa | Roteiro autoral, exemplos cuidadosos, fontes na descrição |
| Shorts | Descoberta e uma ideia memorável | Uma pergunta, uma explicação e uma ressalva essencial; chamada para aprofundar |
| Podcast/episódio em áudio | Formato futuro, fora do primeiro ciclo | Só retomar depois de validar o fluxo de vídeo no YouTube |
| Slides/carrossel | Síntese visual | Uma ideia por quadro, linguagem acessível e referências finais |

Não copiar o artigo integralmente para voz ou vídeo. Não criar volume repetitivo de vídeos com a mesma estrutura superficial. Não omitir ressalvas essenciais ao encurtar o conteúdo.

### 7. Esteira científica e renderização audiovisual — D-011/D-024

A esteira científica do 2ex-lab prepara pesquisa, dossiês e um pacote editorial único, reutilizável por artigo e vídeo. HyperFrames consome o pacote para compor e renderizar o audiovisual; não é fonte de evidência científica e não substitui leitura, verificação ou revisão humana.

#### Fluxo obrigatório

1. **Descoberta:** consultar Crossref, OpenAlex, PubMed e Europe PMC, respeitando disponibilidade, limites e condições de uso.
2. **Seleção e deduplicação:** agrupar registros por DOI, PMID, PMCID, título normalizado e outros identificadores; priorizar relevância, qualidade metodológica, atualidade e acesso verificável.
3. **Verificação:** confirmar metadados, tipo de publicação, população, método, resultados, limitações, financiamento/conflitos e indicadores de acesso/licença na fonte original. Não inferir dados ausentes.
4. **Dossiê científico:** organizar pergunta, método, população, resultados, limitações, o que se pode e não se pode concluir, referências completas e links persistentes. Distinguir evidência, interpretação e lacunas.
5. **Adaptação audiovisual:** definir público, promessa editorial, pergunta central, arco narrativo, roteiro falado autoral, direção visual/storyboard, termos a pronunciar, dados que exigem visualização e ressalvas essenciais.
6. **Pacote de episódio:** gerar um único arquivo Markdown com metadados bibliográficos, identificadores, links para fontes originais, proveniência, licenças verificadas, dossiê, brief, roteiro, storyboard e checklist de acessibilidade/revisão. Conforme D-014, não copiar nem armazenar abstracts/resumos de terceiros ou textos integrais.
7. **Renderização HyperFrames:** o workflow lê o pacote versionado, gera narração local, transcreve localmente, alinha legendas e renderiza MP4. Não exige copiar roteiro, falas ou textos de tela para outra interface.
8. **Artifact e revisão:** disponibilizar MP4, SRT e relatórios como artifact temporário do GitHub Actions. A revisão humana verifica conteúdo, voz, pronúncia, imagens, legendas, acessibilidade, direitos e continuidade visual. A saída não é automaticamente aprovada.
9. **Distribuição:** o workflow não faz upload, deploy, publicação ou agendamento. Qualquer transferência autorizada começa como Privado; publicação pública depende de autorização explícita posterior do fundador.

#### Arquitetura e limites

- Priorizar a esteira científica compartilhada já implementada; não criar outra máquina de estados nem duplicar adaptadores.
- O pacote versionado é a fonte única de roteiro, storyboard, ressalvas e referências.
- HyperFrames é um renderer, não um agente editorial: não pesquisa, não seleciona estudos, não valida afirmações e não reescreve conclusões.
- Narração e transcrição são processadas localmente no runner. A correspondência roteiro/transcrição abaixo de 80% interrompe o render.
- O artifact expira em um dia e fica na execução do GitHub Actions. Não é preview público do site; como o repositório é público, não tratar o arquivo como confidencial nem incluir dados sensíveis.
- Não introduzir serviços pagos, APIs comerciais, créditos, cartões ou plataformas externas de geração.
- Não exigir que o fundador copie, cole ou organize manualmente fontes, falas, legendas ou textos de tela. Sua intervenção concentra-se na revisão editorial e audiovisual.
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

Publicar primeiro o artigo aprovado no site. Publicar os formatos complementares quando estiverem prontos, com ligação clara para a fonte aprofundada.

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

A distribuição em áudio e o Spotify ficam explicitamente fora do primeiro ciclo. Só retomar depois que o fluxo artigo → render HyperFrames → revisão humana estiver validado, publicado e sustentável. Não criar contas, feeds RSS ou integrações de podcast nesta etapa.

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

## 11. Operação audiovisual e publicação no YouTube — regra operacional vigente (D-015)

Esta seção complementa e prevalece sobre referências antigas a ferramentas audiovisuais que tenham sido substituídas por decisões posteriores. O processo deve ser simples, rastreável, gratuito e compatível com a disponibilidade fragmentada do responsável pelo projeto.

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

### 11.3 Renderização, revisão e distribuição — D-024

A geração audiovisual é executada pelo renderizador HyperFrames, diretamente a partir do pacote editorial versionado. O pipeline prepara e renderiza; não publica.

1. **Renderização:** compor cenas, gerar narração local, transcrever, alinhar legendas e renderizar o MP4.
2. **Validação:** verificar dimensões, duração, áudio, alinhamento, layout, contraste e integridade do arquivo.
3. **Artifact:** disponibilizar MP4, SRT e relatórios como artifact temporário do GitHub Actions, sem URL pública.
4. **Revisão humana:** assistir ao vídeo completo e conferir conteúdo, voz, pronúncia, imagens, legendas, acessibilidade, direitos, créditos e metadados.
5. **Transferência:** não automatizar upload. Se houver autorização específica, enviar manualmente como Privado para avaliação.
6. **Publicação:** manter privado até autorização explícita posterior do fundador para tornar público ou agendar.

Não criar previews públicos, deploys, hospedagem temporária ou integrações de upload. Não introduzir serviços externos de geração, cobrança por uso, créditos, cartões ou APIs comerciais. Preservar D-014, D-002 e a direção de arte aprovada. A paleta semântica segue D-013, mas os valores cromáticos exatos dependem da inspeção da imagem-mestra original.

### 11.4 Registro mínimo por peça audiovisual

| Campo | Regra |
| --- | --- |
| Identificador interno | Nome/ID do pacote e do MP4 |
| Artigo de origem | URL canônica do artigo publicado |
| Versão do pacote | Commit/versão consultada |
| Render | Dimensões, duração e resultado do CI |
| Artifact | Nome, data e expiração do artifact do GitHub Actions |
| Legendas | Arquivo SRT e estado da revisão |
| Revisão | Estado da conferência de conteúdo, vídeo e metadados |
| Aprovação | Aprovação humana explícita e data |
| Publicação | Estado, data e URL final, somente quando autorizada |

Não preencher campos desconhecidos com suposições. Marcar como pendente e não avançar etapas que dependam deles.
