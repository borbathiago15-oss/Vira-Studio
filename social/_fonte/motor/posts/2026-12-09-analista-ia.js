// Qua 09/12 · Pilar IA na prática
const POST={tag:'IA NA PRÁTICA',screens:[
 {t:'hook',kicker:'ANALISTA IA',h:'O painel mostra o número. [A IA explica o porquê.]',d:3},
 {t:'say',h:'“Por que a margem [caiu em novembro]?”',sub:'Você pergunta em português. A resposta vem dos dados da sua operação.',d:3.4},
 {t:'list',h:'E a resposta já aponta [onde olhar]:',items:['Hora extra 22% acima no contrato B','Retrabalho concentrado em 2 turnos','Insumo acima do teto desde o dia 14'],mark:'✓',note:'Exemplo com valores ilustrativos',d:4},
 {t:'end',q:'Que pergunta [você faria primeiro] para os seus números?',d:3.4}
],
story:{kicker:'ENQUETE DO DIA',q:'Quando o resultado cai, [quanto tempo] leva para achar o motivo?',opts:['Algumas horas','Dias ou semanas']}
};
