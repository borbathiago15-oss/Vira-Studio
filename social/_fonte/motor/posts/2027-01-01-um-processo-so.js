// Sex 01/01/2027 · Feriado de Ano-Novo, fora do calendário: post leve de marca (pilar da sexta = Conversão), checklist para salvar; ponte com a enquete de 31/12 (primeira mudança de 2027). Sem números, sem cliente, sem tela de sistema.
const POST={tag:'FELIZ 2027',screens:[
 {t:'hook',kicker:'1º DE JANEIRO · PARA SALVAR',h:'2027 não precisa de 10 metas. Precisa de [uma mudança que saia do papel].',d:3.0},
 {t:'list',h:'Escolha [um processo só]:',items:['Qual ainda vive na planilha?','Quem vai ser o dono dele?','Em que dia você começa?'],mark:'?',d:4.2},
 {t:'say',h:'Um processo resolvido [vale mais] que dez planejados.',sub:'O resto entra na fila, com calma.',d:3.0},
 {t:'say',h:'Hoje é feriado: [descanse].',sub:'A lista espera por você na segunda.',d:2.4},
 {t:'end',q:'Qual processo [sai da planilha primeiro] em 2027?',d:3.2}
],
story:{kicker:'FELIZ 2027 · ENQUETE',q:'Sua meta de 2027 já tem [um dono]?',opts:['Já tem dono','Ainda não']}
};
