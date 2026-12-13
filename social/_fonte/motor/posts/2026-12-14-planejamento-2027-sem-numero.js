// Seg 14/12 · Pilar Dor · Planejamento 2027 sem número vira desejo. Sem números, sem cliente.
const POST={tag:'2027',screens:[
 {t:'hook',kicker:'PLANEJAMENTO 2027',h:'Planejamento sem número [vira desejo].',d:2.8},
 {t:'list',h:'Os desejos de todo dezembro:',items:['Vender mais','Cortar custo','Organizar a operação'],mark:'?',d:3.4},
 {t:'say',h:'Meta sem ponto de partida é [chute].',sub:'Sem saber onde está hoje, não dá para saber quanto falta.',d:3.0},
 {t:'list',h:'Antes da meta, [o número de hoje]:',items:['Quanto fatura por mês','Quanto custa cada entrega','Quanto tempo vira retrabalho'],mark:'✓',d:3.4},
 {t:'end',q:'Qual meta de 2027 você [ainda não sabe medir]?',d:3.2}
],
story:{kicker:'ENQUETE DO DIA',q:'Sua meta de 2027 já tem [número de partida]?',opts:['Já tem','Ainda é desejo']}
};
