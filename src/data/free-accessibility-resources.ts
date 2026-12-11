export const freeAccessibilityResources = [
  {
    name: 'Reading mode — Android',
    verifiedAt: '11/12/2026',
    category: 'Leitura e apresentação do texto',
    description: 'Permite ajustar tema, contraste, cor, fonte, tamanho, espaçamento, voz e velocidade de leitura em páginas e aplicativos com textos longos; também pode ler o conteúdo em voz alta.',
    audience: 'Pessoas que desejam reduzir elementos visuais durante a leitura ou experimentar leitura em voz alta. A adequação varia conforme preferência, tarefa e dispositivo.',
    availability: 'A documentação do Google informa Android 9 ou posterior e disponibilidade em celulares Android. É necessário instalar o app Reading mode e conceder as permissões solicitadas.',
    limitations: 'A documentação informa que não há suporte a PDFs, e-mails, mensagens de chat e feeds de redes sociais.',
    privacy: 'A documentação consultada não foi suficiente para avaliar todo o tratamento de dados do app. Revise as permissões e a política de privacidade antes de habilitar recursos de acessibilidade; não use para processar informações sensíveis sem avaliação.',
    cost: 'Não há preço ou assinatura indicado na documentação de suporte consultada; disponibilidade pode variar por aparelho, região e loja.',
    evidence: 'Fonte oficial confirma funcionalidades e requisitos técnicos. Isso não demonstra eficácia clínica ou benefício universal.',
    url: 'https://support.google.com/accessibility/android/answer/13026948?hl=pt-BR',
    sourceLabel: 'Documentação oficial do Google',
    privacyUrl: undefined
  },
  {
    name: 'Acessibilidade — Windows 11',
    verifiedAt: '11/12/2026',
    category: 'Leitura, voz, visão e foco',
    description: 'O sistema reúne recursos como Narrador, Lupa, temas de contraste, acesso por voz, legendas ao vivo e ajustes de texto. A disponibilidade depende da versão e do hardware.',
    audience: 'Pessoas que queiram experimentar leitura de tela, ampliação, controle por voz, legendas ou ajustes visuais no computador.',
    availability: 'A documentação da Microsoft descreve recursos nativos do Windows 11. O menu de acessibilidade é acessado em Configurações ou pelo atalho Windows + U.',
    limitations: 'Nem todos os recursos funcionam em todas as versões, idiomas ou equipamentos. A tradução de legendas tem requisitos adicionais de versão e hardware; não presumir suporte a português para todos os modos.',
    privacy: 'A Microsoft informa que o processamento de áudio e a geração de legendas ao vivo ocorrem no dispositivo e que áudio, dados de voz e legendas não são enviados à nuvem. Essa observação se refere especificamente ao Live Captions, não a todos os recursos do Windows.',
    cost: 'Recursos incluídos no Windows 11; exigem dispositivo e licença compatíveis. Não há compra separada indicada para os recursos descritos.',
    evidence: 'Fontes oficiais documentam a existência e os requisitos das funções. Isso não comprova eficácia clínica ou adequação individual.',
    url: 'https://support.microsoft.com/en-us/accessibility/windows/discover-windows-accessibility-features',
    sourceLabel: 'Documentação oficial da Microsoft',
    privacyUrl: 'https://support.microsoft.com/en-us/accessibility/windows/use-live-captions-to-better-understand-audio'
  },
  {
    name: 'Leitura e fala — iPhone',
    verifiedAt: '11/12/2026',
    category: 'Leitura e apresentação do texto',
    description: 'Os recursos Falar Conteúdo da Tela e Falar Seleção permitem ouvir o texto exibido ou selecionado, ajustar voz, idioma e velocidade da fala.',
    audience: 'Pessoas que prefiram alternar entre leitura visual e escuta, ou testar diferentes formas de acessar textos no iPhone.',
    availability: 'A documentação da Apple orienta ativar em Ajustes → Acessibilidade → Leitura e Fala. Os nomes dos menus podem variar conforme a versão do iOS e o idioma do aparelho.',
    limitations: 'O comportamento depende do aplicativo, do conteúdo exibido e da versão do sistema. A leitura em voz alta não garante interpretação correta de todos os elementos da tela.',
    privacy: 'A documentação consultada descreve a configuração e o uso, mas não é suficiente para caracterizar todos os fluxos de processamento de voz. Consulte as informações de privacidade da Apple para o recurso e não presuma que todos os dados sejam processados localmente.',
    cost: 'Recurso de acessibilidade do sistema; exige iPhone compatível. Não há compra separada indicada na documentação consultada.',
    evidence: 'Fonte oficial confirma funcionalidades e caminhos de configuração. Isso não demonstra eficácia clínica ou benefício universal.',
    url: 'https://support.apple.com/pt-br/guide/iphone/-iph96b214f0/ios',
    sourceLabel: 'Documentação oficial da Apple',
    privacyUrl: undefined
  }
] as const;
