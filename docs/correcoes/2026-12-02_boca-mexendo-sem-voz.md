# Correção: boca da Claudinha mexendo sem voz (faisca-reels, 02/12/2026)

## O que o Daniel viu
"Os 2 vídeos não ficaram certos, tá dessincronizado o áudio com a fala, boca… no final da parte 1 já."

## Causa (com evidência)
- A montagem estava certa: comparando quadro a quadro o final com os vídeos da Higgsfield, cada vídeo tocava no
  segundo previsto (diferença de 0,03 s, um quadro).
- O erro vinha do vídeo gerado: a Higgsfield só aceita áudio em segundos inteiros, então cada fala foi completada com
  silêncio (parte 1: 3,2 s → 4 s). **No silêncio, a IA continua mexendo a boca.** Tira da boca da parte 1 a cada 0,2 s:
  a voz termina em 2,8 s, e de 3,0 s em diante ela mostra os dentes e "fala" sem som.
- O vídeo final mostrava esse silêncio: cada cena durava a fala + 0,35 s de pausa + o silêncio do fim do arquivo da
  voz. Sobra de boca sem voz medida: 0,61 a 0,71 s por trecho e 1,64 s no último.
- O "atraso" que eu tinha medido antes (0 a 0,28 s) comparava **o som** do vídeo da Higgsfield com a nossa voz. Esse som
  é a nossa voz copiada: a medida não dizia nada sobre a boca.

## Teste que falhava antes e passa depois
`scripts/conferencia/conferir_boca_muda.py index.html` mede onde a voz de cada trecho termina (`silencedetect`) e falha
se a cena da pessoa continuar mais de 0,2 s depois.
- Antes: ERRO em todos os trechos (0,61 a 1,64 s), saída 1.
- Depois: 0,15 s em todos, saída 0.

## Correção
No gerador do esboço (`gerar.py`): cada cena termina `fim da voz + 0,15 s` (sem a pausa fixa); o vídeo da pessoa vai só
até ali; se a cena precisar durar mais (o cartão final), o resto mostra o quadro congelado de boca fechada. O vídeo
caiu de 40 s para 36 s (as pausas mortas saíram). Finais refeitos: rascunhos `14` e `15`, copiados para `final/`.
A mesma correção foi para a skill `reels-clone` e para o repositório público `faisca-reels` (gerador e SKILL.md).

## Segunda rodada (o Daniel: "ainda não está correto")

- Teste sem crédito (rascunho 16): usar o **som de dentro do vídeo da Higgsfield** nas cenas dela. Resultado do Daniel:
  "98% já melhorou" → a causa principal era o **encaixe entre a voz da Keren e o vídeo**.
- Por quê: a Higgsfield **não só atrasa, ela estica a fala por dentro** (trecho 2: a voz dentro do vídeo termina 0,37 s
  depois; trecho 7: o atraso cresce de 0,28 s para 0,40 s). Um ajuste fixo (`data-media-start`) nunca acerta.
- Mas o som da Higgsfield **muda a fala**: repetiu "tudo, tudo" (trecho 6) e pronunciou "Reels" estranho (trecho 7), o
  que **não existia** com a voz da Keren (Daniel: "na versão final de antes isso não aparecia").
- **Solução (rascunhos 17 e 18):** manter a voz limpa da Keren e **ajustar o vídeo da boca ao ritmo dela, palavra por
  palavra** (`alinhar_boca.py`): transcrição com tempo nos dois sons, casamento das palavras (difflib) e cada pedaço do
  vídeo entre duas palavras casadas esticado/encolhido (0,5× a 1,6×; os pedaços curtos de palavra repetida somem).
  Conferência da boca sem voz: OK em todos os trechos.
- Lição: **nunca medir a sincronia pelo som do vídeo da Higgsfield** e **nunca usar o som dele no vídeo final**; o
  certo é alinhar o vídeo à voz limpa.
