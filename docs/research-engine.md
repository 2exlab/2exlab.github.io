# Motor de pesquisa research-first — 2ex-lab (D-031)

**Estado:** diretriz aprovada pelo fundador em 16/12/2026 para execução
técnica e documental em branch isolada e PR draft. Merge, deploy e
publicação permanecem gates separados, não autorizados por esta decisão.
Complementa D-029 (posicionamento) e D-030 (Editorial Master do YouTube),
sem revogar decisões anteriores.

## 1. Arquitetura institucional

O 2ex-lab é um laboratório independente de investigação e síntese
multidisciplinar. A hierarquia é research-first:

1. **Research Engine** — identifica pesquisas, descobertas, tendências,
   lacunas e oportunidades de investigação.
2. **Dossiês científicos e técnicos** — organizam, verificam e
   contextualizam as descobertas.
3. **Blog** — biblioteca central e principal repositório público de
   conhecimento.
4. **YouTube** — distribuição audiovisual de investigações selecionadas
   (D-030: 1 vídeo principal/semana + 1 Short, três playlists).
5. **Outros canais** — distribuição complementar, sem esteiras próprias.

O YouTube não determina o que o laboratório pesquisa; o calendário do
YouTube não limita o blog; artigo não é requisito para vídeo e vídeo não
é requisito para artigo. A pauta nasce da investigação.

Identidade: ciência, tecnologia, sistemas, UX e interação
humano-computador, arquitetura da informação, acessibilidade, design
universal, neurodiversidade e experiência humana. Fundador apresentado
conforme D-029 (Gestor de Sistemas e UX Sênior; não é autoridade
clínica), com a pergunta orientadora da variabilidade humana e os quatro
níveis metodológicos (evidência científica, análise profissional,
experiência vivida, hipótese/proposta), sem misturá-los.

## 2. Quatro domínios de pesquisa

Cadastro único em `config/research-topics.json` (versão 4). Não há segundo
motor nem cadastro paralelo.

- **A — Ciência, inteligência e neurodiversidade:** os 18 temas anteriores
  preservados integralmente (2e, altas habilidades, autismo, TDAH,
  dislexia/aprendizagem, desenvolvimento motor, linguagem/comunicação,
  Tourette, outras neurodivergências, neurociência/cognição,
  identificação/avaliação, educação, saúde mental, vida adulta, inclusão,
  genética, interseccionalidade, tecnologias assistivas/IA de suporte).
- **B — UX, HCI e experiência:** UX, interação humano-computador,
  usabilidade e avaliação, design centrado no ser humano, arquitetura da
  informação, design de interação, carga cognitiva, design
  inclusivo/participativo, pesquisa com usuários, ergonomia cognitiva,
  sistemas adaptativos e interfaces inclusivas.
- **C — Gestão, engenharia e arquitetura de sistemas:** gestão de
  sistemas de informação, sistemas sociotécnicos, arquitetura de
  sistemas, engenharia de software e de requisitos, governança de
  tecnologia, produtos digitais, transformação digital, interoperabilidade,
  sistemas complexos, engenharia centrada no ser humano, resiliência,
  privacidade/segurança por design, automação e IA aplicada.
- **D — Acessibilidade e design universal:** design universal, UDL,
  acessibilidade digital/WCAG, acessibilidade cognitiva, tecnologia
  assistiva, acessibilidade na educação, barreiras de participação e
  serviços inclusivos.

Fundamentos gerais de UX/sistemas/design são investigáveis sem relação
direta com neurodivergência; toda pauta precisa de justificativa de
relevância institucional na triagem.

## 3. Interseções

O motor identifica relações entre domínios, não só palavras-chave
isoladas. Há tópicos explícitos de interseção (ex.: UX + autismo;
arquitetura da informação + acessibilidade cognitiva; design universal +
altas habilidades; sistemas sociotécnicos + neurodiversidade; engenharia
de requisitos + variabilidade humana; IA + tecnologias assistivas; UDL +
aprendizagem neurodivergente; ergonomia cognitiva + TDAH; acessibilidade
digital + funções executivas; gestão de sistemas + inclusão; HCI + 2e) e
a classificação de cada registro expõe `primary_domain`,
`secondary_domains`, `domains` e `intersections` (pares como `B×A`),
inclusive quando um mesmo trabalho é descoberto por tópicos de domínios
diferentes e deduplicado.

## 4. Fontes, proveniência e classes de fonte

- **OpenAlex:** provedor primário de descoberta multidisciplinar.
- **Crossref:** enriquecimento e reconciliação bibliográfica por DOI;
  registros só-Crossref não entram na fila (corroboração, não descoberta).
- **PubMed:** literatura biomédica — somente tópicos que tocam o domínio A.
- **Europe PMC:** complemento biomédico e de acesso — idem.

PubMed/Europe PMC não são fontes universais para UX, engenharia e gestão
de sistemas; o roteamento por tópico é declarado na configuração e
validado por `scripts/research_classification.py:validate_config`.

Referenciais normativos/técnicos oficiais (W3C/WAI — WCAG, ISO, CAST —
UDL, NIST, princípios de design universal) ficam registrados em
`normative_references` na configuração, com `source_class`
`normative-reference` ou `technical-guidance`, separados da literatura
(`scholarly-literature`). Norma, recomendação ou framework **não** é
evidência empírica de eficácia. Nenhum adaptador novo foi criado para
essas fontes: são referências de consulta e citação, verificadas na fonte
oficial antes de uso editorial. Sem APIs pagas, assinaturas ou créditos.

Cada registro preserva identificador bibliográfico, título, autores,
data, fonte/venue, DOI ou equivalente, tipo de publicação, área
principal, áreas secundárias, interseções, proveniência
(`source_databases`, `provenance`), situação de acesso, licença somente
quando verificada e sinalização de retratação quando disponível
(`is_retracted`; ausência de sinal não confirma ausência de retratação).

## 5. Priorização editorial

Triagem humana considera, nesta ordem: relevância científica/técnica;
qualidade metodológica ou autoridade do referencial; atualidade;
relevância para as perguntas institucionais; potencial de conexão
multidisciplinar; contribuição ao conhecimento público; possibilidade de
análise profissional legítima do fundador. Número de citações não é
critério isolado; popularidade não substitui qualidade de evidência.

## 6. Pipeline editorial

Descoberta → normalização → deduplicação → classificação → verificação
bibliográfica → triagem editorial → dossiê → seleção da pauta → pacote
editorial → artigo e/ou vídeo → revisão humana → aprovação → publicação
autorizada. A pesquisa é independente do calendário audiovisual. O pacote
pode resultar em artigo, análise técnica, guia evergreen, glossário,
investigação multidisciplinar, episódio, Short, atualização de conteúdo
existente — ou nenhuma publicação, quando a evidência não justificar.

Blog é biblioteca central, não repositório automático de resumos; vale a
D-014 (não copiar abstracts nem textos integrais de terceiros). YouTube
preserva a D-030 integralmente; a seleção de vídeos considera a fila de
pesquisas e a relevância editorial.

## 7. Implementação e limites conhecidos

- Coletor existente (`scripts/discover_research.py`) expandido, sem segunda
  infraestrutura: validação da configuração, roteamento de provedores por
  tópico, classificação na descoberta e backfill em registros legados da
  fila, preservando estado editorial humano e proveniência.
- Deduplicação (`scripts/research_records.py`) une domínios/interseções
  entre provedores e preserva o domínio primário da primeira descoberta.
- Falha de um provedor ou tópico é isolada e registrada em
  `source_warnings`; a fila só é preservada sem escrita se todos os
  provedores habilitados falharem.
- Execução semanal (segundas, 09:00 UTC) e manual preservadas; a fila de
  revisão humana continua sendo o PR de descoberta. Nenhuma automação de
  publicação foi criada.
- **Limite e janela:** mantidos 15 resultados/tópico e 30 dias. Com 55
  tópicos, aumentar o limite inundaria a triagem humana; nos domínios
  amplos (B/C) os 15 mais recentes são uma amostra de descoberta, não
  cobertura exaustiva — limitação conhecida e aceita, mitigada por
  consultas estreitas, cadência semanal e deduplicação acumulativa.
  Reavaliar após o primeiro ciclo real de coleta com a nova configuração.
- O ajuste de paths em `.github/workflows/test-scientific-records.yml` ficou pendente: o push via integração retornou 403 para arquivo de workflow. O `build.yml` já executa todos os testes offline em PRs, então a cobertura de CI existe; falta só o gatilho específico por path.
- Classificação temática é metadado de triagem derivado dos tópicos que
  descobriram o registro; não valida o estudo nem substitui a leitura da
  publicação original.
