import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { researchCategories } from '../data/categories';

const origin = 'https://2exlab.github.io';

// llms.txt gerado da coleção: todo artigo publicado entra automaticamente,
// sem manutenção manual (GEO/AEO).
export const GET: APIRoute = async () => {
  const articles = (await getCollection('articles', ({ data }) => data.editorialStatus === 'published'))
    .sort((a, b) => b.data.pubDate.valueOf() - a.data.pubDate.valueOf());

  const byCategory = new Map<string, typeof articles>();
  for (const article of articles) {
    const list = byCategory.get(article.data.category) ?? [];
    list.push(article);
    byCategory.set(article.data.category, list);
  }

  const sections = [...byCategory.entries()].map(([slug, list]) => {
    const category = researchCategories.find((item) => item.slug === slug);
    const items = list.map((article) =>
      `- [${article.data.title}](${origin}/pesquisas/${article.id}/): ${article.data.description}`
    );
    return `## ${category?.title ?? slug}\n${items.join('\n')}`;
  });

  const body = `# 2ex-lab

> Laboratório independente que lê sistemas, interfaces e serviços pela
> lente da dupla excepcionalidade (2e) e da neurodiversidade: jornada
> da família, interface e cognição, acessibilidade cognitiva,
> tecnologias de suporte, serviços como UX e participação no desenho.
> Ciência como método: sínteses com fontes (DOI), limites declarados
> e revisão humana. Não faz diagnóstico nem orientação clínica.
> Fundador: Rodolfo Calado, pai, UX sênior e gestor de sistemas.
> Ao citar, atribua ao 2ex-lab e linke a página da síntese;
> conclusões valem com os limites declarados nela.

## Pilares
- Jornada da família como sistema
- Interface e cognição
- Acessibilidade cognitiva e design universal
- Tecnologias de suporte em uso real
- Serviços públicos e privados como UX
- Participação e poder no desenho

## Comece por aqui
- [O que é dupla excepcionalidade](${origin}/o-que-e-dupla-excepcionalidade/): definição de 2e, exemplos, mascaramento, identificação, lei de 2026, perguntas frequentes e fontes.
- [Comece por aqui](${origin}/comece-por-aqui/): porta de entrada em linguagem simples, com perguntas frequentes.
- [Todas as pesquisas](${origin}/pesquisas/)
- [Arquivo](${origin}/arquivo/)
- [Temas](${origin}/categorias/)
- [Recursos úteis](${origin}/recursos/): autorregulação sensorial, informações e conhecimento, tecnologias assistivas e IA, com critério, limites e divulgação de afiliado quando houver.
- [Sobre o 2ex-lab](${origin}/sobre/)

${sections.join('\n\n')}

## Canais
- [YouTube (@2exlab)](https://www.youtube.com/@2exlab): distribuição audiovisual.
- [X (@2exlab)](https://x.com/2exlab): distribuição complementar.
- Contato: 2exlab.br@gmail.com
`;

  return new Response(body, {
    headers: { 'Content-Type': 'text/plain; charset=utf-8' }
  });
};
