// Qua 23/12 · Pilar Marca: mensagem de fim de ano. Agradecimento + desejo para 2027 + convite ao descanso. Sem números, sem cliente nomeado, sem tela de sistema.
const POST={tag:'FIM DE ANO',screens:[
 {t:'hook',kicker:'FIM DE 2026',h:'Antes do balanço, [um obrigado].',d:2.6},
 {t:'say',h:'A quem abriu a operação [para a VIRA entrar].',sub:'E a quem acompanhou por aqui ao longo do ano.',d:3.0},
 {t:'list',h:'O que a gente deseja [para 2027]:',items:['Menos retrabalho','Informação no lugar certo','Tempo para descansar de verdade'],mark:'✓',d:3.6},
 {t:'say',h:'Desligue o notebook. [Janeiro espera.]',sub:'Planejamento bom pede cabeça descansada.',d:2.8},
 {t:'end',q:'O que você quer [deixar em 2026]?',d:3.2}
],
story:{kicker:'ENQUETE DO DIA',q:'O que você quer [deixar em 2026]?',opts:['Retrabalho','Planilha paralela']}
};
