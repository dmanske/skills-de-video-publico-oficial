// Uma entrada por tela, na ordem. Tipos: capa, lista, comparacao, prova, final. O contador sai sozinho.
// *asteriscos* pintam o trecho com a cor de destaque. "foto" e "imagem" são arquivos ao lado do carrossel.html.
window.TELAS = [
  { tipo: "capa", titulo: "Pão de *fermentação natural*", texto: "Três coisas que mudam o resultado em casa.", botao: "Salve para consultar", foto: "" },
  { tipo: "lista", rotulo: "Antes de começar", titulo: "O que *separar*", itens: [
    ["1", "Fermento ativo", "Ele dobra de tamanho depois de alimentado."],
    ["2", "Farinha com mais proteína", "A massa segura melhor o gás."],
    ["3", "Balança", "Pesar evita massa mole demais."],
  ] },
  { tipo: "comparacao", rotulo: "O erro comum", titulo: "Tempo ou *ponto?*", ruim: ["Pelo relógio", "Esperar 4 horas em qualquer clima."], bom: ["Pelo ponto", "Esperar a massa crescer e formar bolhas."], nota: "Dia frio pede mais tempo que dia quente." },
  { tipo: "prova", rotulo: "Exemplo", titulo: "Água na *medida*", numero: "350 g", legenda: "de água para 500 g de farinha, ou seja, *70%* de hidratação.", imagem: "" },
  { tipo: "final", titulo: "Quer a *receita?*", texto: "Comente *PÃO* que a gente manda por mensagem.", botao: "Siga @padaria.exemplo" },
];
