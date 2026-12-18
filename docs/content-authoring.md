# Conteúdo científico sobre 2e e neurodivergências

Add one Markdown file per research synthesis in `src/content/pesquisas/`. The filename becomes the permanent article slug.

Only entries with `editorialStatus: published` are exposed as public article pages. A published entry must include both `reviewedBy` and `reviewedAt`; the content schema rejects publication without those human-review fields.

## Frontmatter template

```yaml
---
title: "A descriptive title for the research synthesis"
description: "A concise summary between 40 and 180 characters, grounded in the cited research."
resumoSimples:
  pontos:
    - "Ponto principal em linguagem simples, fiel ao texto da postagem."
    - "Segundo ponto, com números sempre acompanhados de contexto."
    - "Terceiro ponto."
    - "Quarto ponto."
    - "Quinto ponto."
  limites: "Limites do estudo e o que ele não demonstra. Este resumo não substitui avaliação profissional."
pubDate: 2026-11-27
authors:
  - "2ex-lab Editorial Team"
category: "dupla-excepcionalidade-2e"
tags:
  - "dupla-excepcionalidade"
  - "neurodivergencia"
sourceType: "systematic-review"
evidenceStatus: "peer-reviewed"
editorialStatus: "in-review"
sourceUrl: "https://doi.org/10.xxxx/example"
citations:
  - title: "Title of the original research"
    url: "https://doi.org/10.xxxx/example"
    doi: "10.xxxx/example"
---
```

Allowed source types: original-study, systematic-review, meta-analysis, review, dataset, preprint, report.

Allowed evidence statuses: peer-reviewed, preprint, official-report, evidence-uncertain.

Editorial workflow: discovered → metadata-checked → synthesis-draft → in-review → approved → published. Use correction-needed when a published article requires investigation or correction.

Never invent DOI values, source metadata, authors, review status, or evidence. Keep drafts unpublished until the source has been checked and a human reviewer has approved the final text.

## Resumo em linguagem simples (D-032)

Toda postagem publicada inclui o botão expansível "Resumo em linguagem simples" (campo `resumoSimples` no frontmatter). O schema exige o campo para `editorialStatus: approved` ou `published`.

- Resumo pré-gerado com apoio de IA a partir do texto integral da própria postagem; nunca IA ao vivo no clique, API paga ou créditos.
- 3 a 5 pontos em PT-BR simples (padrão: 5), frases curtas, sem afirmação, número ou conclusão que não esteja na postagem. Números sempre com contexto/denominador.
- `limites` é exibido como "O que este resumo não diz": desenho do estudo, país/amostra e o que não foi demonstrado; em tema clínico, fechar com "Este resumo não substitui avaliação profissional."
- Sem recomendação de diagnóstico ou tratamento individual e sem promessa de eficácia.
- O fundador revisa e aprova o texto exato do resumo antes da publicação, como o restante da postagem.
