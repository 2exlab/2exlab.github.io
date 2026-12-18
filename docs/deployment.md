# Publicação com GitHub Pages

- Repositório: `2exlab/2exlab.github.io`
- Site: https://2exlab.github.io/
- Base path: `/`

## Regra de publicação

O deploy é **somente manual**, pelo workflow `Deploy 2ex-lab to GitHub Pages`
(`.github/workflows/deploy.yml`, acionado por `workflow_dispatch`), e exige
autorização específica do fundador para a versão a publicar. Push ou merge na
`main` não publica o site; o workflow `Build site` (push na `main`, pull
request e acionamento manual) apenas valida o código.

Não altere esse fluxo para deploy automático sem decisão registrada.

## Procedimento autorizado

1. Confirme que a `main` contém exatamente a versão aprovada e que o build/CI
   correspondente concluiu com sucesso.
2. Com autorização específica, acione manualmente **Deploy 2ex-lab to GitHub
   Pages** em Actions e acompanhe os jobs `build` e `deploy` até o fim. O job
   `build` valida as páginas geradas e os links internos antes do upload; após
   o deploy, o workflow envia as URLs do sitemap ao IndexNow
   (`continue-on-error`, ou seja, falha nesse envio não invalida o deploy).
3. Verifique no site público, no mínimo: página inicial, `/pesquisas/`,
   `/sobre/`, `/rss.xml`, `/sitemap.xml`, `/robots.txt` e `/llms.txt`.
4. Registre a URL do run, o commit publicado e o resultado da verificação na
   documentação operacional.

## Rollback

Se a versão publicada apresentar problema, o rollback é um novo deploy manual,
também autorizado, da versão anterior conhecida como boa. Atenção: o
`workflow_dispatch` é acionado a partir de uma branch ou tag, não de um commit
avulso. Portanto, crie uma branch ou tag temporária apontando para o commit
conhecido como bom e acione o workflow a partir dessa referência (conferindo
antes se o `deploy.yml` dessa referência continua manual), ou reverta a
alteração por pull request aprovado e faça novo deploy da `main`. Não reescreva
o histórico da `main` para desfazer uma publicação.

## Segurança editorial

O workflow publica somente o conteúdo versionado no repositório. A coleção de
artigos filtra automaticamente tudo que não esteja com
`editorialStatus: published`; a validação exige identificação de revisor
humano e data de revisão.
