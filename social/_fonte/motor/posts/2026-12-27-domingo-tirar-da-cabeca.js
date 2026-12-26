// Dom 27/12 · Post leve de marca (fora do calendário), checklist para salvar; último domingo do ano, descanso de verdade; ponte para o tema de segunda (o erro de janeiro: começar o ano sem número). Sem números, sem cliente, sem tela.
const POST={tag:'DOMINGO',screens:[
 {t:'hook',kicker:'DOMINGO · PARA SALVAR',h:'Folga com a cabeça no trabalho [não é folga].',d:2.8},
 {t:'list',h:'Antes de 2027, [tire da cabeça]:',items:['O que ficou pendente?','Quem é o dono de cada item?','Qual é o primeiro de janeiro?'],mark:'?',d:4.0},
 {t:'say',h:'O que está no papel [para de pesar].',sub:'A cabeça descansa quando a lista existe.',d:3.0},
 {t:'say',h:'Amanhã: [o erro de janeiro].',sub:'Começar o ano sem número.',d:2.6},
 {t:'end',q:'O que você precisa [tirar da cabeça] antes de 2027?',d:3.2}
],
story:{kicker:'ENQUETE DE DOMINGO',q:'A sua cabeça [já está de folga]?',opts:['Já desliguei','Ainda no trabalho']}
};
