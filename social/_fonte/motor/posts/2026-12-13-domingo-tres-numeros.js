// Dom 13/12 · Post leve de marca (fora do calendário), checklist para salvar; ponte para o tema de segunda (Planejamento 2027 sem número). Sem números, sem cliente.
const POST={tag:'DOMINGO',screens:[
 {t:'hook',kicker:'DOMINGO · PARA SALVAR',h:'Antes de segunda: [3 números] que você deveria saber',d:2.8},
 {t:'list',h:'[Sem abrir planilha:]',items:['Quanto entrou na semana','O que ficou pendente','Onde a equipe perdeu tempo'],mark:'?',d:3.8},
 {t:'say',h:'Precisou [caçar] o dado? O problema não é você.',sub:'É o processo que esconde a informação.',d:3.0},
 {t:'say',h:'Planejar 2027 começa por [enxergar a semana].',sub:'Amanhã: planejamento sem número vira desejo.',d:2.8},
 {t:'end',q:'Qual desses números você [não sabe] hoje?',d:3.2}
],
story:{kicker:'ENQUETE DE DOMINGO',q:'Você sabe [quanto entrou] esta semana?',opts:['Sei de cabeça','Preciso abrir a planilha']}
};
