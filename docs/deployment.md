# Publicação com GitHub Pages

- Repositório: `2exlab/2exlab.github.io`
- Site: https://2exlab.github.io/
- Base path: `/`

## Regra de publicação

O deploy é **somente manual**, pelo workflow `Deploy 2ex-lab to GitHub Pages`
(`.github/workflows/deploy.yml`, acionado por `workflow_dispatch`), e exige
autorização específica do fundador para a versão a publicar. Push ou merge na
`main` não publica o site; o workflow de build de PR apenas valida o código.

Não altere esse fluxo para deploy automático sem decisão registrada.

## Procedimento autorizado

1. Confirme que a `main` contém exatamente a versão aprovada e que o build/CI
   correspondente concluiu com sucesso.
2. Com autorização específica, acione manualmente **Deploy 2ex-lab to GitHub
   Pages** em Actions e acompanhe os jobs `build` e `deploy` até o fim.
3. Verifique no site público, no mínimo: página inicial, `/pesquisas/`,
   `/sobre/`, `/rss.xml`, `/sitemap.xml`, `/robots.txt` e `/llms.txt`.
4. Registre a URL do run, o commit publicado e o resultado da verificação na
   documentação operacional.

## Rollback

Se a versão publicada apresentar problema, o rollback é um novo deploy manual,
também autorizado, do commit anterior conhecido como bom. Não reescreva o
histórico da `main` para desfazer uma publicação.

## Segurança editorial

O workflow publica somente o conteúdo versionado no repositório. A coleção de
artigos filtra automaticamente tudo que não esteja com
`editorialStatus: published`; a validação exige identificação de revisor
humano e data de revisão.
