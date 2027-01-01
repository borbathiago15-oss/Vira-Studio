// Sáb 02/01/2027 · Fora do calendário: post leve de marca (pilar de sábado), checklist para salvar; ponte para a volta da equipe na segunda 04/01. Sem números, sem cliente, sem tela de sistema.
const POST={tag:'SÁBADO',screens:[
 {t:'hook',kicker:'SÁBADO · PARA SALVAR',h:'Segunda a equipe volta. [Você sabe o que ficou parado?]',d:3.0},
 {t:'list',h:'As 3 perguntas [da primeira segunda]:',items:['O que ficou parado nas festas?','Quem está com cada pendência?','O que vence nesta semana?'],mark:'?',d:4.2},
 {t:'say',h:'Se para responder você liga para três pessoas, [o problema não é a equipe].',sub:'É onde a informação mora.',d:3.2},
 {t:'say',h:'Hoje ainda é sábado: [aproveite].',sub:'As perguntas esperam por você na segunda.',d:2.4},
 {t:'end',q:'Qual é a [primeira pergunta] que você faz na segunda?',d:3.2}
],
story:{kicker:'ENQUETE DE SÁBADO',q:'Na segunda, você sabe [o que ficou parado]?',opts:['Sei de cabeça','Vou ter que perguntar']}
};
