// Sáb 12/12 · Post leve de bastidor ligado ao pilar Conversão da semana (fatos da página virastudio.uk/diagnostico, sem números de resultado)
const POST={tag:'BASTIDOR',screens:[
 {t:'hook',kicker:'BASTIDOR · DIAGNÓSTICO',h:'O que acontece nos [20 minutos] do diagnóstico?',d:2.8},
 {t:'list',h:'[Na conversa:]',items:['Como o trabalho acontece hoje','Onde a informação se perde','O que mais consome tempo'],mark:'✓',d:3.6},
 {t:'list',h:'Você sai [com o mapa]:',items:['O que digitalizar primeiro','Por que começar por ali','Proposta só se fizer sentido'],mark:'✓',d:3.4},
 {t:'say',h:'Não precisa de sistema? [A gente diz.]',sub:'Às vezes um sistema pronto resolve.',d:2.8},
 {t:'end',q:'Qual processo você [levaria] para essa conversa?',d:3.2}
],
story:{kicker:'PERGUNTA DO DIA',q:'O que você levaria [para o diagnóstico]?',opts:['Planilhas soltas','Aprovação no WhatsApp']}
};
