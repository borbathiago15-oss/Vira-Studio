// Sáb 26/12 · Post leve de marca (fora do calendário), checklist para salvar; semana entre Natal e Ano-Novo, ponte para o tema de segunda (o erro de janeiro: começar o ano sem número). Sem números, sem cliente, sem tela.
const POST={tag:'SÁBADO',screens:[
 {t:'hook',kicker:'SÁBADO · ENTRE FESTAS',h:'Metade da equipe de folga. [A operação aguenta?]',d:2.8},
 {t:'list',h:'O teste [da semana de festas]:',items:['Alguém aprova sem você?','A informação está fora da cabeça?','Dá para saber o status do dia?'],mark:'?',d:3.8},
 {t:'say',h:'Se tudo depende de você, [não é folga].',sub:'É trabalho com o celular na mão.',d:3.0},
 {t:'say',h:'Anote o que [travou] nesta semana.',sub:'É o primeiro item da lista de janeiro.',d:2.8},
 {t:'end',q:'O que [travou] na sua operação esta semana?',d:3.2}
],
story:{kicker:'ENQUETE DE SÁBADO',q:'A sua operação [roda sem você]?',opts:['Roda tranquila','Celular não para']}
};
