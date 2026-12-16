# Descoberta automatizada de literatura

O coletor semanal é o Research Engine da arquitetura research-first (D-031; documento canônico: `docs/research-engine.md`). Consulta OpenAlex (provedor primário multidisciplinar) e Crossref (enriquecimento por DOI), com PubMed e Europe PMC como complementos biomédicos restritos aos tópicos do domínio A. O perfil em `config/research-topics.json` (versão 4) cobre quatro domínios — A ciência/inteligência/neurodiversidade, B UX/HCI/experiência, C gestão/engenharia/arquitetura de sistemas, D acessibilidade/design universal — e interseções explícitas entre eles.

## Escopo editorial

A descoberta prioriza pesquisas sobre:
- dupla excepcionalidade e interseção entre altas habilidades e condições, deficiências ou diferenças do neurodesenvolvimento;
- altas habilidades e superdotação;
- autismo, TDAH, dislexia, discalculia, disgrafia e outras diferenças/neurodivergências;
- coordenação motora, linguagem, comunicação, Tourette e outras condições do neurodesenvolvimento;
- cognição, funções executivas, processamento sensorial e neurociência;
- identificação, avaliação, diagnóstico diferencial, mascaramento e vieses de reconhecimento;
- educação, práticas pedagógicas, saúde mental, bem-estar, vida adulta, acessibilidade, direitos e interseccionalidade;
- tecnologias assistivas, comunicação aumentativa e alternativa, acessibilidade digital e inteligência artificial **quando investigadas como suporte** à aprendizagem, comunicação, organização, autorregulação, participação, autonomia ou qualidade de vida de pessoas 2e/neurodivergentes.

Desde a D-031, UX, sistemas, acessibilidade, design universal e IA aplicada são campos legítimos de investigação, inclusive em fundamentos gerais sem relação direta com neurodivergência — sempre com justificativa de relevância institucional na triagem. Ferramentas e produtos continuam avaliados por evidências de benefício, limitações, riscos, privacidade, vieses, acessibilidade e autonomia, não por novidade ou apelo comercial; cobertura genérica de tecnologia sem pergunta institucional não é pauta.

Neurodivergência é um termo abrangente, não um diagnóstico único. As categorias não pressupõem que todas as pessoas neurodivergentes tenham as mesmas características, necessidades ou experiências. A dupla excepcionalidade deve ser tratada com precisão, considerando a coexistência de altas habilidades/superdotação com uma ou mais condições, deficiências ou diferenças que podem afetar desenvolvimento, aprendizagem ou funcionamento.

## Sinais de tendências da internet

A descoberta acadêmica continua sendo a base da pauta científica. Em paralelo, a equipe editorial pode observar tendências de busca, notícias, redes sociais e comunidades para identificar dúvidas emergentes, termos em circulação e possíveis lacunas de informação. Esses sinais devem ser registrados separadamente da fila bibliográfica e nunca tratados como evidência. O procedimento de triagem, as fontes e os critérios de publicação estão em `docs/trend-monitoring.md`.

A rotina automatizada atual consulta bases acadêmicas (OpenAlex e Crossref); ela **não monitora automaticamente** redes sociais, mecanismos de busca ou tendências em tempo real. A observação de tendências é uma etapa editorial complementar, feita com fontes públicas e gratuitas quando disponíveis. Não adicionar serviços pagos ou scraping frágil para simular monitoramento contínuo.

## Agenda e execução manual

- Agenda: segundas-feiras às 09:00 UTC.
- Execução manual: GitHub → Actions → Discover scientific literature → Run workflow.
- A integração inicial com OpenAlex não exige chave de API nem segredo no repositório.

## O que o coletor faz

- Consulta os temas definidos no perfil editorial especializado em OpenAlex e Crossref.
- Consolida registros que aparecem nas duas bases pelo DOI, mantendo a proveniência das fontes.
- Trata campos ausentes como desconhecidos; por exemplo, ausência de sinalização de retratação no Crossref não equivale a confirmação de que o trabalho não foi retratado.
- Busca publicações dos últimos 30 dias por padrão (configurável), com limite superior na data UTC atual.
- Descarta defensivamente registros com data futura.
- Armazena título, autores, data, tipo de trabalho, periódico/fonte, DOI, OpenAlex ID, metadados de acesso aberto, citações e URL de origem quando disponíveis.
- Deduplica por DOI ou OpenAlex ID.
- Preserva decisões editoriais e proveniência de registros ainda pertencentes ao escopo atual.
- Exclui trabalhos identificados como retratados na consulta e mantém o campo de retratação nos metadados.

## Salvaguardas editoriais

Descoberta bibliográfica não é revisão por pares. Contagem de citações é metadado contextual, não indicador isolado de qualidade. Acesso aberto não concede automaticamente permissão para republicar texto integral. Cada registro deve ser conferido na página do periódico ou repositório antes da síntese.

A fila de revisão não equivale a endosso científico. A equipe editorial deve verificar DOI, autoria, tipo de publicação, avisos de retratação/correção, relevância para 2e/neurodivergências, licença e limitações da evidência. Estudos observacionais, preprints e relatos individuais devem ser identificados como tais; associação não deve ser apresentada como causalidade. Para estudos de tecnologia/IA, verificar também conflito de interesse, tamanho e diversidade da amostra, acessibilidade real, privacidade e desfechos relevantes para os usuários.

A automação não cria nem publica páginas de artigos. O pull request é a etapa de revisão humana.

## Dados

- Perfil: `config/research-topics.json`
- Fontes: [OpenAlex](https://openalex.org/) e [Crossref REST API](https://api.crossref.org/)
- Coletor: `scripts/discover_research.py`
- Fila: `data/discovery/inbox.json`
- Workflow: `.github/workflows/discover-research.yml`

A fila é uma lista de descoberta para triagem, não uma bibliografia de conclusões endossadas pelo 2ex-lab.
## Operação D-031 (research-first)

- Cada tópico declara domínio principal, domínios secundários e provedores permitidos; `scripts/research_classification.py` valida a configuração e classifica registros com `primary_domain`, `secondary_domains`, `domains`, `intersections` e `source_class`.
- PubMed/Europe PMC só são consultados para tópicos que tocam o domínio A; falha de provedor/tópico é isolada e registrada em `source_warnings`.
- Referenciais normativos/técnicos oficiais (W3C/WAI, ISO, CAST, NIST) ficam em `normative_references` na configuração, separados da literatura; norma não é evidência empírica.
- Limite de 15 resultados/tópico e janela de 30 dias mantidos: nos domínios amplos (B/C) é amostra de descoberta, não cobertura exaustiva. Reavaliar após o primeiro ciclo real com a nova configuração.
- A fila continua review-only: descoberta não publica artigo nem vídeo.
