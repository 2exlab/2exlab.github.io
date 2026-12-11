# Distribuição e mensuração — 2ex-lab

Data de referência: 11/12/2026.

## Objetivo

Aumentar a descoberta dos conteúdos e medir resultados sem rastreamento invasivo, custos adicionais ou rotinas pesadas para o fundador. A métrica principal é a descoberta qualificada de pesquisas; alcance bruto não substitui relevância, confiança ou leitura.

## Baseline confirmado

| Canal/indicador | Estado observado | Interpretação |
|---|---|---|
| Google Search Console — últimos 28 dias | 0 cliques e 0 impressões retornados | Não há desempenho orgânico mensurável no período consultado. Não prova ausência absoluta de visitantes. |
| Google Search Console — últimos 3 meses (08/09 a 08/12/2026) | 0 linhas retornadas para páginas, consultas e dispositivos | A propriedade não apresentou dados de desempenho nessas dimensões no período de 90 dias. |
| Inspeção de URLs no Search Console | Homepage, /pesquisas/, /sobre/, sitemap, robots, RSS e seis artigos recentes retornaram “URL is unknown to Google” | O Google ainda não apresenta estado de indexação conhecido para essas URLs na propriedade consultada. A inspeção não é um rastreamento ao vivo. |
| Propriedade GA4 | Propriedade e web stream configurados; ID G-GG6S038SX0 | Configuração administrativa não comprova coleta no site. |
| Tag GA4 no site publicado | Não instalada; PR #31 permanece draft | Não considerar sessões, eventos ou conversões GA4 como métricas disponíveis. |
| Canal YouTube | @2exlab; 0 inscritos, 0 visualizações acumuladas e 0 vídeos na consulta vidIQ de 11/12/2026 | Canal identificado, mas sem audiência pública mensurável até a consulta. |
| GitHub Pages | Deploy manual concluído na execução #48810812433 | CI/deploy concluído; a verificação HTTP independente das rotas ficou pendente no registro operacional. |
| RSS | Feed /rss.xml implementado | Canal de distribuição disponível para leitores RSS. |
| Sitemap e robots | Rotas Astro implementadas | Estrutura técnica presente; ainda é necessário confirmar processamento/indexação pelo Google. |

## Fontes e limites

- Google Search Console conectado à propriedade https://2exlab.github.io/.
- Google Analytics Admin: propriedade properties/566847789, web stream 16466703134, medição G-GG6S038SX0. A saúde administrativa reportou um stream, sem problemas de configuração, mas isso não confirma recebimento de eventos.
- vidIQ: canal UCmwmVmsEZTCxRDpgRIMNgdw, handle @2exlab.
- Repositório: 2exlab/2exlab.github.io, branch principal main.
- A ausência de dados não deve ser convertida em zero quando a fonte não os disponibilizar. Registrar período, origem e limitações em cada relatório.

## Estratégia de distribuição

1. **Busca orgânica:** manter sitemap e robots acessíveis, canonical correto, páginas públicas rastreáveis, referências científicas e links internos úteis.
2. **RSS:** disponibilizar feed para leitores e agregadores; não exigir e-mail ou cadastro.
3. **Compartilhamento direto:** preservar links de compartilhamento nos artigos e facilitar a cópia do endereço.
4. **YouTube:** seguir D-021. Vídeo gerado e enviado manualmente como Privado; vidIQ só depois da avaliação inicial; publicação somente com autorização explícita.
5. **Redes sociais:** criar presença apenas quando houver canal ativo e capacidade de manter uma cadência sustentável. Não inventar perfis ou adicionar links para contas inexistentes.
6. **Comunidade:** perguntas de leitores podem orientar novas pautas, sem serem tratadas como evidência científica nem expor relatos pessoais.

## Mensuração sem rastreamento no site

Enquanto a privacidade e o custo zero forem prioritários, usar fontes agregadas e ferramentas de plataforma:

- Search Console: cliques, impressões, CTR, posição, consultas, páginas, países e dispositivos.
- YouTube Studio: visualizações, impressões, CTR de miniaturas, duração média, tempo de exibição e inscritos, quando houver vídeos públicos.
- GitHub Insights → Traffic: visualizações e visitantes da página do repositório, além de clones, com janela curta de retenção. Isso não mede visitas ao site GitHub Pages; usar apenas como indicador complementar de interesse no repositório, nunca como audiência editorial.
- Plataformas de afiliados: cliques, pedidos e comissões apenas quando houver programa realmente aprovado e ativo.
- Apoio via Pix: valores recebidos observados no canal financeiro do projeto; não instalar pixels ou identificadores de doadores no site.

Não somar métricas de plataformas diferentes como se representassem pessoas únicas. Não inferir conversão ou causalidade a partir de correlação temporal.

## Rotina mínima

Uma revisão mensal é suficiente no estágio atual:

1. Registrar período e data da consulta.
2. Anotar Search Console: cliques, impressões, CTR, posição e cinco principais páginas/consultas, se houver dados.
3. Registrar YouTube Studio apenas quando houver vídeos.
4. Consultar GitHub Traffic como indicador complementar.
5. Registrar resultados agregados de afiliados e apoio financeiro somente se existirem.
6. Escolher no máximo uma melhoria editorial/distributiva para o mês seguinte.

## GA4 e privacidade

O PR #31 (instalação de GA4) deve permanecer draft. A propriedade administrativa existe, mas a tag não está no site publicado. Não integrar a tag sem uma revisão específica de privacidade, finalidade, minimização, retenção, consentimento e transparência, com atualização da nota pública de privacidade. Não instalar pixels de anúncios, remarketing ou analytics comportamental.

## Indexação — procedimento

- Sitemap canônico: https://2exlab.github.io/sitemap.xml.
- Robots: https://2exlab.github.io/robots.txt.
- Propriedade Search Console: https://2exlab.github.io/.
- A inspeção inicial encontrou as URLs como desconhecidas pelo Google. Verificar no Search Console se o sitemap foi adicionado e processado; se não, submetê-lo uma única vez pela tela de Sitemaps.
- IndexNow é útil para mecanismos compatíveis, mas não substitui o sitemap nem o fluxo de descoberta do Google.
- Solicitações de indexação individuais devem ser reservadas a páginas prioritárias e só depois de corrigir eventuais problemas técnicos. Não repetir submissões em massa.

## Próximos indicadores de sucesso

O primeiro marco não é receita. É sair de “URL desconhecida” para rastreamento/indexação conhecida e começar a registrar impressões orgânicas. Depois, observar crescimento de cliques qualificados, leituras de artigos, consumo audiovisual e, por último, interesse e receita de recomendações úteis.
