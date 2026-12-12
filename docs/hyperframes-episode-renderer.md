# Renderizador audiovisual — HyperFrames

## Objetivo e fluxo

O pacote editorial versionado é a única fonte de roteiro, storyboard, ressalvas e referências. O renderizador não pesquisa, não altera o roteiro e não decide o que é cientificamente válido.

1. A esteira científica prepara o dossiê e o pacote editorial.
2. A revisão humana aprova roteiro, storyboard e afirmações antes da renderização.
3. O workflow executa narração local com Kokoro-82M, transcrição local com Whisper e alinhamento de legendas.
4. HyperFrames compõe as cenas e renderiza o MP4.
5. O CI verifica dimensões, duração, presença de áudio, correspondência entre roteiro e transcrição, layout e contraste.
6. O MP4, o SRT e os relatórios ficam disponíveis como artifact do GitHub Actions por 1 dia, sem preview público do site. Como o repositório é público, o artifact não deve ser tratado como confidencial.
7. A revisão humana do vídeo continua obrigatória. Upload, publicação ou agendamento não são executados pelo workflow.

## Episódio 01

Fonte padrão: docs/production-packages/episodio-01-altas-habilidades-aprendizagem-2e.md. O mesmo renderer aceita outro pacote Markdown com sete cenas por meio da variável HYPERFRAMES_EPISODE_SOURCE; sem essa variável, o Episódio 01 permanece como padrão.

- Master: 16:9, 1920×1080, 30 fps.
- Duração editorial prevista: 150–195 segundos.
- Sete cenas, conforme roteiro e storyboard do pacote.
- Narração pt-BR gerada localmente; velocidade Kokoro padrão 0,90. Mantém-se a voz feminina pf_dora; o ajuste de velocidade busca reduzir a cadência artificialmente lenta sem trocar o motor. A naturalidade final depende da revisão humana.
- Legendas sincronizadas são queimadas no vídeo e também entregues em \`.srt\`.
- A correspondência roteiro/transcrição deve ser de pelo menos 80%; abaixo disso, o render é interrompido.
- O artefato é marcado como \`internal-review-only\` e \`publish_authorized=false\`.

## Redução do trabalho manual

Não é necessário copiar roteiro, falas, textos de tela ou legendas para outra interface. O render é acionado automaticamente quando a PR altera os arquivos relevantes; o fundador só precisa abrir o artifact de revisão e avaliar o resultado. Uma execução manual pode ser iniciada pela aba Actions quando necessário.

Execução local, se desejada:

\`\`\`bash
bash scripts/render_hyperframes_episode.sh
\`\`\`

Requisitos locais: Python 3.10+, Node.js 22.19+, FFmpeg/FFprobe e internet na primeira execução para baixar CLI e modelos. A execução não altera dependências do Astro.

## Direção de arte e limite conhecido

A composição usa uma gramática editorial minimalista, cenas tipográficas e diagramas conceituais derivados do storyboard. A paleta semântica segue as famílias previstas na D-013 (azul-marinho, azul-petróleo e âmbar). Como a imagem-mestra original e seus códigos exatos não estão versionados no repositório, o render registra explicitamente a paleta como rascunho semântico. Isso não substitui a comparação humana com a referência visual original; não alegar fidelidade cromática exata.

Os diagramas são metáforas conceituais. Não inventam proporções, resultados, instrumentos ou pontos de corte. Os números exibidos são os que constam no pacote aprovado.

## Custo, privacidade e publicação

- Usa runner padrão do GitHub Actions e dependências open-source; não adiciona serviço pago, cartão, API comercial ou hospedagem.
- Telemetria HyperFrames desativada.
- Áudio e transcrição são processados no runner; não são enviados a APIs externas.
- O artifact de revisão fica disponível na execução do GitHub Actions por 1 dia; se o gate falhar, um artifact diagnóstico preserva relatórios e metadados pelo mesmo prazo. Como o repositório é público, não deve ser tratado como confidencial; não incluir dados sensíveis.
- Não cria preview público, site temporário, deploy, upload, agendamento ou publicação.
- Nenhum vídeo pode ser publicado sem revisão humana própria e autorização explícita do fundador.

## Critério de aceite

O motor só será considerado adequado se produzir MP4 com 1920×1080, áudio inteligível, duração dentro do intervalo editorial, legendas sincronizadas, zero erro de render, zero warning de layout e nenhuma ocorrência de `content_overlap` ou `text_occluded`, sem extrapolação visual/científica. As legendas devem manter intervalo mínimo de 80 ms entre blocos consecutivos e fonte de pelo menos 44 px no master 1080p. Falha em qualquer critério bloqueia o artifact final e exige corrigir a etapa específica, sem trocar de ferramenta por conveniência.
