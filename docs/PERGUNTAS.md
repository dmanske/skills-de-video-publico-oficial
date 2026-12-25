# Perguntas e problemas comuns

**Preciso pagar alguma coisa?** A skill é de graça. Você paga o Claude Code e os geradores que usar. Até o ensaio em 3D não se gasta crédito de vídeo.

**Quanto custa um vídeo?** Depende do gerador. Conte de duas a três vezes os segundos do final, porque teste e correção entram na conta. A skill diz o custo antes de cada cena.

**Só tenho gerador no celular ou no navegador.** Funciona. A skill entrega o texto de cada pedido e a lista de imagens para anexar; você baixa o resultado e põe na pasta `Chegando`.

**O ensaio em 3D ficou feio.** É para ser simples. Ele só acerta câmera, lente, gesto e tempo; o realismo vem do gerador de vídeo.

**O rosto não ficou igual.** Quase sempre faltou foto. Mande fotos reais em oito posições, tiradas a dois metros, e as expressões que a cena pede. Imagem feita por IA não serve de referência de rosto.

**"Não abri o ensaio na porta 5173".** O `npm run dev` precisa estar ligado, dentro de `programas/`. Se a porta estiver ocupada, use `npx vite --port 5174` e ponha `PORTA=5174` antes do comando.

**"O ensaio mudou depois que a ficha foi medida".** É a trava. Rode o `medir-cameras.mjs` de novo e atualize o pedido: gerar com números velhos joga crédito fora.

**A página mostra a miniatura e diz que o original não está no computador.** O arquivo foi movido ou está em outro disco. Traga de volta ou diga "atualiza meus projetos".

**Passei os vídeos para um HD. E a página?** Abra o `Ver meus vídeos.html` (ou `Ver meus projetos.html`) do HD e clique em "Como atualizar esta página". O texto para colar no Claude já vem com o caminho certo.

**Posso usar em outro assistente que não o Claude Code?** Os textos e os programas são arquivos comuns. A instalação automática é só para o Claude Code.
