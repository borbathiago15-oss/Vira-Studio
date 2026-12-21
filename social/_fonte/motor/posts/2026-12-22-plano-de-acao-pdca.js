// Ter 22/12 · Pilar Sistema em ação · Plano de Ação e PDCA: meta 2027 com dono e prazo. Sem tela de sistema (não há telas de exemplo do módulo), sem números, sem cliente.
const POST={tag:'PLANO DE AÇÃO',screens:[
 {t:'hook',kicker:'META 2027',h:'Meta sem dono e sem prazo [não sai da reunião].',d:2.8},
 {t:'list',h:'Como a meta costuma morrer:',items:['Ata da reunião que ninguém abre','"Todo mundo" responsável','Cobrança só no fim do ano'],mark:'−',d:3.4},
 {t:'say',h:'Plano de ação é [quem, o quê e até quando].',sub:'E o PDCA garante que alguém confere se funcionou.',d:3.0},
 {t:'list',h:'No sistema, cada ação [tem ciclo]:',items:['Dono e prazo em cada ação','Status visível para a equipe','Resultado checado antes de ajustar'],mark:'✓',d:3.6},
 {t:'end',q:'Sua meta de 2027 [já tem dono e prazo]?',d:3.2}
],
story:{kicker:'ENQUETE DO DIA',q:'Suas ações de 2027 [têm dono e prazo]?',opts:['Já têm','Ainda não']}
};
