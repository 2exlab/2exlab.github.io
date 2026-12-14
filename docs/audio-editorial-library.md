# Biblioteca de pacotes editoriais de áudio — 2ex-lab

**Finalidade:** manter acessíveis e reutilizáveis os pacotes editoriais usados para gerar áudios no Gemini Notebook/NotebookLM.  
**Estado deste registro:** inventário inicial, reconstruído a partir do histórico disponível em 2026-12-14. Não substitui os textos originais dos pacotes quando estes não foram recuperados integralmente.

## Regras de organização

Cada pacote deve permanecer separado em quatro camadas:

1. **Dossiê editorial/científico:** pergunta, público, promessa, conceitos, evidências, fontes verificadas, limitações e ressalvas.
2. **Direção dos apresentadores:** formato, dinâmica, tom, profundidade, sequência de tópicos e transições.
3. **Configuração do Gemini Notebook:** modo de geração, idioma, duração e campo exato em que as instruções devem ser inseridas.
4. **Prompt/instrução literal:** texto integral pronto para copiar, sem paráfrases.

Não completar lacunas com conteúdo inventado. Quando o texto original não estiver disponível, marcar explicitamente como “texto integral pendente de recuperação”. Preservar a distinção entre Audio Overview/Resumo em Áudio e Video Overview/Resumo em Vídeo.

## Pacotes de áudio identificados

### Áudio 01 — O Paradoxo da Dupla Excepcionalidade

- **Tema/título recuperado:** “O Paradoxo da Dupla Excepcionalidade”.
- **Uso:** geração de áudio/episódio no Gemini Notebook.
- **Registro técnico associado:** áudio original de 24min16s, mencionado no histórico de produção audiovisual.
- **Conteúdo editorial detalhado:** o título e o uso estão confirmados; o texto integral do pacote, a pergunta central, a sequência de tópicos e as instruções literais de geração não foram recuperados integralmente nesta consolidação.
- **Configuração do Gemini Notebook:** pendente de confirmação documental.
- **Texto literal pronto para colar:** pendente de recuperação; não reconstruir por suposição.
- **Estado:** identificado; ficha incompleta.

### Áudio 02 — Personalizar o Resumo em Áudio

- **Título/ação recuperada:** “Personalizar o Resumo em Áudio”.
- **Tema:** analisar o risco de mascaramento em sistemas de personalização automática.
- **Ênfases explicitamente solicitadas:**
  - Foco pedagógico.
  - Visão acadêmica.
  - Riscos práticos.
  - Uso da IA.
- **Uso:** orientação para personalização de um Resumo em Áudio/Audio Overview no Gemini Notebook.
- **Distinção importante:** os quatro itens acima são focos editoriais, não evidências nem conclusões prévias. O áudio deve examinar criticamente quando a personalização pode ocultar necessidades, simplificar perfis ou produzir uma representação incompleta; não presumir que todo sistema de personalização causa mascaramento.
- **Configuração do Gemini Notebook:** o histórico recuperado não confirma com segurança o modo, idioma ou duração selecionados. Não preencher por inferência.
- **Texto literal do campo de instruções:** não recuperado integralmente nesta consolidação.
- **Estado:** tema e focos confirmados; ficha incompleta.

## Material histórico relacionado — não contar automaticamente como um dos dois pacotes atuais

### 2ex-lab — Audiocast Episódio 01

O histórico registra um pacote chamado **“2ex-lab — Audiocast Episódio 01”**, em arquivo anteriormente descrito como `2-ex-lab-audiocast-episodio-01-pacote-unico.md`, com aproximadamente 4.770 palavras. A descrição recuperada informa:

- Dossiê científico com cinco referências.
- Roteiro dialogado em nove blocos.
- Dois apresentadores.
- Discussão de dupla excepcionalidade, mascaramento, compensação e identificação.
- Integração contextual de UX, acessibilidade e tecnologia.
- Limitações da evidência, direção audiovisual e instruções de geração.

O caminho informado no histórico não foi localizado na `main` durante esta consolidação. Portanto, o conteúdo integral e o estado atual desse arquivo precisam ser verificados antes de reutilização. Tratar como referência histórica, não como substituto dos dois registros de áudio acima.

Também existe na `main` o documento `docs/notebooklm-ep01-source-pack.md`, “Duas excepcionalidades, uma pessoa”, que é um pacote de produção de **vídeo** com fontes, roteiro e Video Overview. Não classificá-lo como pacote de áudio.

## Padrão para novos pacotes

Adicionar cada novo pacote com esta ficha:

- **ID e título:**
- **Tipo:** Audio Overview / outro formato de áudio.
- **Pergunta central:**
- **Público prioritário:**
- **Promessa editorial e limites:**
- **Focos obrigatórios:**
- **Estrutura/conteúdo a cobrir:**
- **Fontes e evidências verificadas:**
- **Limitações e afirmações proibidas:**
- **Configuração do Gemini Notebook:** modo, idioma, duração.
- **Campo exato para inserir instruções:**
- **Prompt literal pronto para copiar:**
- **Revisão pós-geração:** precisão, completude, naturalidade, pronúncia, equilíbrio entre apresentadores e ressalvas.
- **Estado:** rascunho / pronto para gerar / gerado / revisado / aprovado.

## Regras operacionais permanentes

- Investimento financeiro zero; não habilitar serviços pagos, billing ou APIs pagas.
- Seguir a D-014: não importar páginas de terceiros, abstracts/resumos, PDFs ou textos integrais de terceiros como fontes do Gemini Notebook. Links externos servem para leitura e verificação humana.
- Seguir a D-021: inclusão manual do pacote pela interface; não configurar OAuth, sincronização por API ou ingestão automatizada.
- O Gemini Notebook é ferramenta de geração, não autoridade científica. Verificar afirmações e limitações antes e depois da geração.
- Revisão humana obrigatória. Nenhum áudio, vídeo ou conteúdo derivado é publicado sem autorização explícita.
- Manter pacotes de áudio e vídeo em categorias separadas, mesmo quando compartilham uma pauta ou dossiê científico.

## Próxima manutenção

Recuperar os textos integrais originais dos dois pacotes de áudio a partir das conversas correspondentes e substituir as marcações de pendência por transcrições literais verificadas. Até lá, esta biblioteca funciona como índice confiável do que foi confirmado, não como reprodução integral dos prompts.
