// Post fixado no topo do perfil · Oferta do diagnóstico
// Falta o bloco "resultado real de cliente": entra numa v2 quando houver um resultado confirmado e autorizado.
const POST={tag:'COMECE AQUI',screens:[
 {t:'hook',kicker:'DIAGNÓSTICO GRATUITO',h:'O que digitalizar [primeiro] na sua empresa?',d:3},
 {t:'say',h:'20 minutos de conversa. [Online e sem custo.]',sub:'Gestor falando com gestor: você conta como a operação funciona hoje, sem compromisso de contratar.',d:3.4},
 {t:'list',h:'O que a sua empresa recebe:',items:['Onde a operação perde tempo','Onde a informação se perde','O mapa do que digitalizar primeiro'],mark:'✓',d:3.8},
 {t:'list',h:'Quem conduz: [Thiago Borba]',items:['14 anos em operação e gestão','Six Sigma Green e Black Belt','MBA em IA para Negócios'],mark:'✓',d:3.4},
 {t:'end',q:'Qual processo você [tiraria da planilha] amanhã?',d:3.4}
],
story:{kicker:'PERGUNTA DO DIA',q:'Se pudesse digitalizar [um processo] amanhã, qual seria?',opts:['Financeiro','Operação']}
};
