// Sáb 19/12 · Post leve de marca (fora do calendário), checklist para salvar; ligado ao pilar Conversão da semana (diagnóstico em janeiro). Sem números, sem cliente, sem tela.
const POST={tag:'SÁBADO',screens:[
 {t:'hook',kicker:'SÁBADO · PARA SALVAR',h:'Faxina de dezembro: [a planilha também entra].',d:2.8},
 {t:'list',h:'O que sempre [aparece na gaveta]:',items:['“Controle_final_v3”','Duas versões do mesmo cadastro','Aba que só uma pessoa entende'],mark:'−',d:3.5},
 {t:'list',h:'A faxina [em 3 passos]:',items:['Escolher a versão que vale','Dar um dono para cada controle','Arquivar o que ninguém abre'],mark:'✓',d:3.6},
 {t:'say',h:'Digitalizar bagunça só [muda a bagunça de lugar].',sub:'Primeiro arruma. Depois vira sistema.',d:2.9},
 {t:'end',q:'Qual planilha você [aposentaria] hoje?',d:3.2}
],
story:{kicker:'ENQUETE DE SÁBADO',q:'Você tem uma planilha [“final_v3”]?',opts:['Tenho, e várias','Aqui é uma só']}
};
