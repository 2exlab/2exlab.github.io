# SEO, GEO e AEO — rotina permanente do 2ex-lab

Objetivo do fundador (22/12/2026): ser encontrado primeiro em busca
tradicional (SEO), busca generativa/IA (GEO) e motores de resposta (AEO).
Nenhuma técnica garante primeiro lugar; a rotina maximiza a chance com
custo zero, sem ferramenta paga, sem rastreamento comportamental (D-023).

## O que já roda sozinho

- Canonical, robots `index,follow,max-image-preview:large`, hreflang pt-BR.
- Sitemap dinâmico (`/sitemap.xml`) com artigos, temas com 2+ artigos e tags (temas com 1 artigo são `noindex` por desenho, até ganharem o segundo); robots.txt
  aponta o sitemap e libera explicitamente crawlers de IA (GPTBot,
  OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, CCBot).
- IndexNow após cada deploy (Bing/Yandex e motores de resposta que o usam).
- Grafo de entidade em toda página: Organization + Person (fundador) +
  WebSite com `@id` estáveis e `sameAs` (YouTube, X, GitHub).
- Artigo: schema Article (autor organização, `reviewedBy` fundador,
  `abstract` do resumo simples, citações/DOI, áudio) + BreadcrumbList.
- `/comece-por-aqui/`: FAQPage com as perguntas visíveis da página.
- `og:image` 1200×630 e Twitter `summary_large_image` em toda página.
- `/llms.txt` gerado da coleção: todo artigo publicado entra sozinho,
  agrupado por tema, com orientação de citação para motores de IA.
- RSS com todos os artigos.

## Checklist de cada artigo novo (esteira semanal)

1. Título com a pergunta/termo que a pessoa buscaria, sem clickbait;
   ideal até ~60 caracteres no trecho principal (o restante pode detalhar).
2. `description` de 120–180 caracteres respondendo a pergunta em 1 frase,
   com o limite da evidência quando couber.
3. Primeiro parágrafo responde direto (AEO); depois o contexto.
4. Subtítulos H2 em forma de pergunta quando natural; resposta curta
   logo abaixo de cada um antes de aprofundar.
5. `resumoSimples` (D-032) e áudio (D-033) — já exigidos pelo schema;
   o resumo vira `abstract` no schema Article.
6. Citações com DOI/URL no frontmatter — viram `citation`/`isBasedOn`.
7. Tags e categoria coerentes (alimentam sitemap, llms.txt e relacionados).
8. Links internos: pelo menos 1 artigo anterior e a página do tema.
9. Nada de promessa clínica nem de ranking; evidência × hipótese separados.

## Monitoramento (custo zero)

- Search Console: conferir indexação/sitemap e consultas 1×/mês;
  registrar cliques/impressões/posição média sem inventar métrica.
- Bing Webmaster Tools (importa do Search Console): alimenta Copilot.
- Teste manual trimestral em ChatGPT/Perplexity/Gemini com 5 perguntas
  do tema: o 2ex-lab é citado? com link? registrar data e resultado.
- Se o sitemap voltar a "couldn't fetch": conferir
  https://2exlab.github.io/sitemap.xml no navegador e reenviar uma vez.

## Fora de escopo sem decisão do fundador

Ferramenta paga, GA4/pixels, compra de links, guest post pago,
tradução automática em massa, FAQ inventado sem pergunta real na página.
