// Biblioteca evergreen de /recursos/ — decisão do fundador em 22/12/2026.
// Quatro categorias permanentes; cada item explica por que ajuda, para quem
// faz sentido e quais são os limites. Nenhuma promessa clínica ou de
// resultado. Itens de afiliado só entram depois, com comissão e link
// confirmados e aprovação do fundador na versão exata (D-023); a estrutura
// abaixo já aceita relationship: 'affiliate' com selo e rel sponsored.
export type RecursoEvergreen = {
  name: string;
  why: string;
  audience: string;
  limitations: string;
  relationship: 'free' | 'reference' | 'affiliate';
  image: string;
  imageAlt: string;
  links: { label: string; url: string; external?: boolean }[];
  lastChecked: string;
};

export type CategoriaRecursos = {
  id: string;
  title: string;
  intro: string;
  items: RecursoEvergreen[];
};

export const recursosEvergreen: CategoriaRecursos[] = [
  {
    id: 'autorregulacao-sensorial',
    title: 'Autorregulação sensorial',
    intro: 'Recursos para ajustar o ambiente — som, luz, fundo sonoro. Descritos pelo que são e pelo uso possível; nenhum promete tratar ou regular sintoma.',
    items: [
      {
        name: 'myNoise — paisagens sonoras ajustáveis',
        why: 'Gera fundos sonoros constantes e previsíveis — chuva, ruído marrom, ventilador, floresta — com controles para montar a mistura do seu jeito. Um som de fundo estável pode mascarar ruídos imprevisíveis do ambiente, que são os que mais interrompem. Gratuito para começar, sem assinatura.',
        audience: 'Quem trabalha melhor com um fundo sonoro controlado do que com silêncio ou com o barulho aleatório da casa e da rua.',
        limitations: 'É preferência pessoal, não efeito garantido; parte do catálogo é paga (compra única). Volume alto por muito tempo faz mal a qualquer ouvido.',
        relationship: 'free',
        image: 'recursos/mynoise.svg',
        imageAlt: 'Cartão verde com ondas sonoras e o texto myNoise, paisagens sonoras ajustáveis',
        links: [{ label: 'Site oficial do myNoise', url: 'https://mynoise.net/', external: true }],
        lastChecked: '22/12/2026'
      }
    ]
  },
  {
    id: 'informacoes-e-conhecimento',
    title: 'Informações e conhecimento',
    intro: 'Referências gratuitas e estáveis para aprender na fonte, não no resumo.',
    items: [
      {
        name: 'Cartilha de Acessibilidade na Web (W3C Brasil) + COGA (W3C)',
        why: 'As referências gratuitas e estáveis do tema. A cartilha, em português, cobre o básico bem feito para gestores e desenvolvedores. O COGA (“Making Content Usable”) vai além da WCAG e trata de acessibilidade cognitiva — memória, atenção, linguagem clara — que é onde a neurodiversidade entra no design.',
        audience: 'Quem constrói ou contrata produtos digitais e quer a fonte, não o resumo.',
        limitations: 'O COGA é orientação complementar (não é requisito de conformidade) e está em inglês; a cartilha cita versões anteriores da WCAG em trechos.',
        relationship: 'free',
        image: 'recursos/cartilha-coga.svg',
        imageAlt: 'Cartão amarelo com desenho de livro aberto e o texto Cartilha W3C + COGA, acessibilidade web e cognitiva',
        links: [
          { label: 'Cartilha W3C Brasil', url: 'https://www.w3c.br//pub/Materiais/PublicacoesW3C/cartilha-w3cbr-acessibilidade-web-fasciculo-IV.html', external: true },
          { label: 'COGA — Making Content Usable (W3C)', url: 'https://www.w3.org/TR/coga-usable/', external: true }
        ],
        lastChecked: '22/12/2026'
      }
    ]
  },
  {
    id: 'tecnologias-assistivas',
    title: 'Tecnologias assistivas',
    intro: 'Comece pelo que já vem no aparelho: recurso nativo e gratuito costuma ser a recomendação mais honesta.',
    items: [
      {
        name: 'Leitores de tela gratuitos e nativos',
        why: 'Transformam o conteúdo da tela em fala e permitem usar computador e celular sem depender da visão. A recomendação honesta é começar pelo que já vem no aparelho: VoiceOver (Apple), TalkBack (Android) e Narrador (Windows) são nativos; o NVDA é gratuito e de código aberto para Windows.',
        audience: 'Pessoas cegas ou com baixa visão — e quem desenvolve e precisa testar o próprio produto como ele será ouvido.',
        limitations: 'A curva de aprendizado existe; a qualidade depende de o site ou aplicativo ser bem construído.',
        relationship: 'free',
        image: 'recursos/leitores-de-tela.svg',
        imageAlt: 'Cartão azul com desenho de alto-falante e o texto Leitores de tela, gratuitos e nativos do aparelho',
        links: [{ label: 'Download oficial do NVDA (NV Access)', url: 'https://www.nvaccess.org/download', external: true }],
        lastChecked: '22/12/2026'
      },
      {
        name: 'VLibras',
        why: 'Suíte gratuita e de código aberto (governo federal e UFPB) que traduz conteúdos em português para Libras com avatar, no navegador, no celular e em sites. Amplia o acesso de pessoas surdas a conteúdo digital em português.',
        audience: 'Pessoas surdas usuárias de Libras e quem publica conteúdo e quer uma camada a mais de acesso.',
        limitations: 'Tradução automática é complementar — não substitui intérprete humano onde a legislação exige (aula, audiência, ato oficial).',
        relationship: 'free',
        image: 'recursos/vlibras.svg',
        imageAlt: 'Cartão azul com figura humana em linha e o texto VLibras, português para Libras com avatar',
        links: [{ label: 'Página oficial do VLibras (gov.br)', url: 'https://www.gov.br/governodigital/pt-br/acessibilidade-e-usuario/vlibras', external: true }],
        lastChecked: '22/12/2026'
      },
      {
        name: 'Leitura Imersiva / Modo de Leitura (Microsoft)',
        why: 'Abre o texto limpo, em tela cheia, com leitura em voz alta e destaque palavra a palavra, foco de linha e espaçamento ajustável — dentro do Edge e dos aplicativos Microsoft que muita gente já usa. Reduz a fricção de ler texto longo na tela sem instalar nada.',
        audience: 'Quem lê melhor ouvindo junto, perde a linha em texto denso ou quer controlar espaçamento e contraste da leitura.',
        limitations: 'Só funciona dentro dos produtos Microsoft e do Edge. Fonte ou cor de fundo “para dislexia” é conforto pessoal — a evidência não sustenta efeito de leitura, e não vendemos isso como solução.',
        relationship: 'free',
        image: 'recursos/leitura-imersiva.svg',
        imageAlt: 'Cartão azul com linhas de texto e foco de linha, texto Leitura Imersiva',
        links: [{ label: 'Documentação oficial da Microsoft', url: 'https://support.microsoft.com/en-us/education/learning-accelerators/use-immersive-reader-in-microsoft-edge', external: true }],
        lastChecked: '22/12/2026'
      }
    ]
  },
  {
    id: 'ia',
    title: 'IA',
    intro: 'Usos reais, com os limites declarados. Como mostramos no artigo “IA generativa: prótese executiva ou máquina de mascaramento?”, pessoas neurodivergentes já usam IA como apoio — mas nenhum estudo mediu eficácia, e há riscos de mascaramento e de privacidade. Esta categoria recomenda usos e recursos nativos, não marcas.',
    items: [
      {
        name: 'IA generativa de texto como apoio executivo',
        why: 'Reescrever um e-mail difícil, quebrar uma tarefa grande em passos, resumir um texto longo, ensaiar uma conversa. São os usos que usuários neurodivergentes relatam nos estudos de IHC que o blog sintetizou: a IA como camada entre a pessoa e as instituições.',
        audience: 'Quem trava na escrita formal, no planejamento ou na comunicação com serviços e quer um rascunho para editar — não um substituto do próprio juízo.',
        limitations: 'Sem avaliação de eficácia; as respostas tendem a soar “neurotípicas” demais, o que pode virar mascaramento assistido; não cole dados sensíveis em chatbot comercial; confira fatos, porque o modelo erra com confiança.',
        relationship: 'reference',
        image: 'recursos/ia-apoio-executivo.svg',
        imageAlt: 'Cartão cinza com balão de conversa e o texto IA como apoio executivo',
        links: [{ label: 'Leia a síntese no blog: prótese executiva ou mascaramento?', url: 'pesquisas/ia-protese-executiva-mascaramento/' }],
        lastChecked: '22/12/2026'
      },
      {
        name: 'Ditado por voz nativo do sistema',
        why: 'Falar em vez de digitar, com o recurso que já vem no celular e no computador (teclado de voz no Android e no iPhone; ditado por voz no Windows e no macOS). Para quem a escrita é o gargalo — velocidade, ortografia, cansaço — ditar o rascunho e corrigir depois costuma destravar o começo.',
        audience: 'Quem produz texto longo e trava na digitação.',
        limitations: 'O reconhecimento erra, principalmente nomes e termos técnicos; conforme o sistema, o áudio pode ser processado em nuvem — verifique a configuração de privacidade do seu aparelho.',
        relationship: 'free',
        image: 'recursos/ditado-por-voz.svg',
        imageAlt: 'Cartão cinza com desenho de microfone e o texto Ditado por voz, falar em vez de digitar',
        links: [],
        lastChecked: '22/12/2026'
      },
      {
        name: 'Legendas automáticas em tempo real',
        why: 'Recursos como o Live Caption geram legenda na hora para vídeos e chamadas, no aparelho. Ajuda a acompanhar fala em ambiente ruidoso, com sotaque difícil ou quando processar o áudio sozinho não basta — ler junto é uma segunda via de entrada.',
        audience: 'Pessoas surdas ou com perda auditiva, quem processa melhor lendo e quem assiste a conteúdo sem poder ouvir.',
        limitations: 'A transcrição automática erra e não substitui legenda profissional nem janela de Libras onde elas são exigidas.',
        relationship: 'free',
        image: 'recursos/legendas-automaticas.svg',
        imageAlt: 'Cartão cinza com retângulo de legenda e o texto Legendas automáticas',
        links: [{ label: 'Legendas ao vivo no Windows (documentação oficial)', url: 'https://support.microsoft.com/en-us/accessibility/windows/use-live-captions-to-better-understand-audio', external: true }],
        lastChecked: '22/12/2026'
      }
    ]
  }
];
