// Ter 15/12 · Pilar Sistema em ação · Passagem de Turno. Sem tela (não há telas de exemplo), sem números, sem cliente.
const POST={tag:'O TURNO',screens:[
 {t:'hook',kicker:'PASSAGEM DE TURNO',h:'O turno acaba. [O problema fica.]',d:2.8},
 {t:'list',h:'Como a passagem costuma ser:',items:['Recado no grupo do WhatsApp','Caderno que ninguém relê','"Depois eu te explico"'],mark:'−',d:3.4},
 {t:'say',h:'O que não foi registrado [não foi passado].',sub:'E o próximo turno descobre a pendência do pior jeito.',d:3.0},
 {t:'list',h:'No sistema, a passagem [tem roteiro]:',items:['Pendências e ocorrências por posto','Quem assume confirma o que recebeu','Histórico para consultar depois'],mark:'✓',d:3.6},
 {t:'end',q:'Na sua operação, a passagem de turno [fica registrada onde]?',d:3.2}
],
story:{kicker:'ENQUETE DO DIA',q:'Sua passagem de turno [fica registrada]?',opts:['Fica no sistema','Fica no grupo']}
};
