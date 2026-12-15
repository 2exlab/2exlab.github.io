# Fluxo operacional — YouTube 2ex-lab

**Regra vigente:** D-028 (2026-12-15). Objetivo: fluxo simples, gratuito, rastreável e com mínima intervenção do fundador.

## 1. Preparação editorial
- Selecionar uma das três esteiras: descobertas científicas, O QUE É? (evergreen) ou Tecnologia que inclui.
- Definir pergunta, público, necessidade, promessa e duração-alvo.
- Pesquisar fontes científicas/técnicas verificáveis; registrar afirmações, método, população, limitações e referências.
- Confirmar artigo de origem publicado quando o episódio depender de artigo do site.
- Preparar pacote único com roteiro falado, fontes permitidas, direção visual, acessibilidade e metadados preliminares.
- Aplicar D-014: links de terceiros servem à leitura humana; não importar abstracts/resumos, PDFs ou textos integrais de terceiros no NotebookLM.

## 2. Áudio no NotebookLM
- Inserir manualmente o pacote editorial autoral no NotebookLM/Gemini Notebook.
- Gerar/exportar áudio ou narração. Video Overview não é etapa obrigatória.
- Conferir se o áudio está completo, inteligível, sem cortes e fiel ao pacote. Não tratar a saída da IA como fonte científica.

## 3. MP4 no BiepBop
- Importar o áudio aprovado no BiepBop.
- Gerar um único MP4, preservando o preset, template e composição aprovados.
- Não alterar renderizações HyperFrames já validadas nem redesenhar a composição sem solicitação específica.
- Preferir 10–12 minutos quando a pauta permitir; teto interno de 13min30s, sempre abaixo de 15 minutos.

## 4. Revisão humana integral
O fundador revisa o MP4 completo e confere:
- fidelidade científica e ausência de afirmações não sustentadas;
- narração, inteligibilidade, ritmo, cortes, sincronização e áudio;
- duração e integridade do arquivo;
- consistência visual, legibilidade móvel, contraste e legendas;
- direitos autorais, créditos, privacidade, consentimento e disclosures;
- link do artigo de origem e chamada voluntária de apoio Pix na descrição.

**Gate:** sem aprovação explícita do MP4 final para upload, não iniciar importação no vidIQ.

## 5. Importação e rascunho pelo vidIQ
1. Confirmar canal @2exlab conectado e com permissão de publicação.
2. Usar `vidiq_video_upload` para importar o MP4 à biblioteca vidIQ. Isso não envia o vídeo ao YouTube.
3. Criar rascunho com `vidiq_social_post_draft_create`, destino YouTube e o ID da mídia importada.
4. Preencher título, descrição, tags e `privacyStatus=private`.
5. Incluir obrigatoriamente na descrição: “Apoie voluntariamente o 2ex-lab: https://2exlab.github.io/sobre/#apoie”.
6. Conferir no rascunho o canal, mídia, título, descrição, tags, link Pix e visibilidade.
7. Mostrar o rascunho exato ao fundador para aprovação.

A criação do rascunho não publica nem envia o vídeo. A aprovação deve ser específica para o MP4, metadados e visibilidade apresentados.

## 6. Envio privado e conferência
- Somente após aprovação explícita do rascunho exato, usar `vidiq_social_post_publish`.
- Se o YouTube exigir verificação adicional, interromper e aguardar a ação do fundador.
- Confirmar status final, URL/ID real, canal, título, descrição, tags e visibilidade **Privado**.
- Registrar o resultado em VIDEO_LOG_TEMPLATE.md.
- Se houver erro, estado incerto ou falha, não repetir automaticamente nem criar upload duplicado; consultar o status do rascunho e registrar o impedimento.

## 7. Publicação pública ou agendamento
A aprovação para upload privado não autoriza tornar público nem agendar. Exigir autorização explícita, inequívoca e específica para o vídeo, a versão de metadados, a visibilidade e, se aplicável, a data/hora. Sem autorização, manter Privado.

## Contingência
Se importação, rascunho ou envio pelo vidIQ falhar, interromper e registrar o erro. YouTube Studio pode ser usado apenas como contingência manual, após autorização específica; não é o fluxo padrão.

## Responsabilidades
| Parte | Responsabilidade |
|---|---|
| Esteira editorial 2ex-lab | Pesquisa, dossiê, pacote, roteiro, metadados preliminares e checagem. |
| NotebookLM | Gerar áudio/narração a partir do pacote autoral. |
| BiepBop | Montar/renderizar um único MP4 a partir do áudio, preservando o preset aprovado. |
| Fundador | Revisar o MP4, aprovar o arquivo, conferir o rascunho e autorizar upload/publicação em gates separados. |
| vidIQ | Importar o MP4, preparar o rascunho YouTube e executar o envio após aprovação explícita. |
| YouTube | Hospedar o vídeo e aplicar a visibilidade solicitada. |

## Restrições
- Investimento financeiro zero; sem plano/créditos pagos, trial com cobrança ou cartão.
- Sem OAuth/API própria ou automação de ingestão.
- Não publicar, agendar, mudar privacidade ou editar vídeo existente sem aprovação específica.
- Não inventar estado de upload, URL, visibilidade, tags aplicadas ou conclusão.
- Respeitar direitos autorais, privacidade, LGPD e revisão humana.
