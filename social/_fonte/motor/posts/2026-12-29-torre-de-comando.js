// Ter 29/12 · Pilar Sistema em ação · Torre de Comando: a operação inteira numa tela só, com exceção, dono e decisão. Sem tela de sistema (não há telas de exemplo do módulo), sem números, sem cliente.
const POST={tag:'TORRE DE COMANDO',screens:[
 {t:'hook',kicker:'SISTEMA EM AÇÃO',h:'Para saber o que atrasou, [você liga para quatro pessoas]?',d:2.8},
 {t:'list',h:'Sem torre de comando, a gestão é assim:',items:['Status pelo WhatsApp','Cada área com sua planilha','Problema descoberto pelo cliente'],mark:'−',d:3.4},
 {t:'say',h:'Torre de comando é [uma tela para a operação inteira].',sub:'Não para ver tudo: para ver o que saiu do normal.',d:3.0},
 {t:'list',h:'O que ela [precisa mostrar]:',items:['O que está fora do prazo','Quem é o dono de cada problema','O que pede decisão hoje'],mark:'✓',d:3.6},
 {t:'end',q:'Hoje, quanto tempo você leva para [saber o que atrasou]?',d:3.2}
],
story:{kicker:'ENQUETE DO DIA',q:'Você sabe o que atrasou hoje [sem precisar perguntar]?',opts:['Sei na hora','Preciso ligar']}
};
