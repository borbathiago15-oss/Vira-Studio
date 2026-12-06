// Seg 07/12 · Pilar Dor
const POST={tag:'A MARGEM',screens:[
 {t:'hook',kicker:'FECHAMENTO DO MÊS',h:'Fechou o mês e a [margem não veio].',d:3},
 {t:'list',h:'E ninguém sabe dizer onde ela ficou:',items:['Hora extra fora do previsto','Retrabalho que não vira número','Custo que só aparece na fatura'],mark:'?',d:3.8},
 {t:'bars',h:'A margem que [sumiu no caminho]:',bars:[{l:'Planejada',v:18,txt:'18%'},{l:'Realizada',v:11,txt:'11%'}],max:20,gap:'−7 p.p. · <b>onde foi parar?</b>',note:'Valores ilustrativos. Faça a conta com os seus.',d:3.6},
 {t:'say',h:'A margem não some no fechamento. [Some no dia a dia.]',sub:'Com o custo aparecendo por dia, dá tempo de corrigir antes do mês acabar.',d:3},
 {t:'end',q:'Qual dos três [pesa mais] na sua margem?',d:3.4}
],
story:{kicker:'ENQUETE DO DIA',q:'Você sabe a sua margem [antes] do fechamento?',opts:['Sei, todo dia','Só no fim do mês']}
};
