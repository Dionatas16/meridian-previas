import os, html, urllib.parse
E=html.escape
EMB={
'wings':'<svg viewBox="0 0 120 60" fill="currentColor"><path d="M60 30 C45 28 30 20 4 8 C14 24 30 36 52 38 Z"/><path d="M60 30 C75 28 90 20 116 8 C106 24 90 36 68 38 Z"/><path d="M52 42 C40 42 28 40 16 34 C26 46 40 50 56 48Z"/><path d="M68 42 C80 42 92 40 104 34 C94 46 80 50 64 48Z"/></svg>',
'eagle':'<svg viewBox="0 0 60 60"><circle cx="30" cy="30" r="27" fill="none" stroke="currentColor" stroke-width="3"/><text x="30" y="40" text-anchor="middle" font-family="Bebas Neue,Impact,sans-serif" font-size="32" fill="currentColor">B</text></svg>',
'shears':'<svg viewBox="0 0 80 80" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round"><circle cx="24" cy="62" r="9"/><circle cx="56" cy="62" r="9"/><path d="M29 54 L58 10M51 54 L22 10"/></svg>',
'pole':'<svg viewBox="0 0 40 90"><defs><pattern id="s" width="40" height="24" patternUnits="userSpaceOnUse" patternTransform="skewY(-30)"><rect width="40" height="8" fill="#d62828"/><rect y="8" width="40" height="8" fill="#fff"/><rect y="16" width="40" height="8" fill="#1d4ed8"/></pattern></defs><rect x="8" y="10" width="24" height="70" rx="12" fill="url(#s)" stroke="#fff" stroke-width="2"/></svg>',
}

def _mono(l):
    return '<svg viewBox="0 0 60 60"><circle cx="30" cy="30" r="27" fill="none" stroke="currentColor" stroke-width="3"/><text x="30" y="41" text-anchor="middle" font-family="Bebas Neue,Impact,sans-serif" font-size="32" fill="currentColor">'+l+'</text></svg>'
for _l in "AVQPH": EMB['m'+_l]=_mono(_l)
for _k,_l in {"mEx":"E","mB":"B","mI":"I","mM":"M","mEl":"E","mO":"O","mJ":"J"}.items(): EMB[_k]=_mono(_l)
S=[dict(
 slug="studio-liow",name="Studio Liow Barber",short="Studio Liow",bairro="São Cristóvão",tel="(45) 99829-4321",wa="5545998294321",
 ig="studioliowbarber",emb="wings",kicker="Barbearia · Cascavel-PR",
 h1="Elevar a sua imagem.",lead="Especialistas em elevar a sua imagem. Agende seu horário e venha viver a experiência Studio Liow.",
 addr="R. Paranaguá, 3062 · São Cristóvão · Cascavel-PR",hours="",
 bg="#08080a",fg="#f5f5f5",mut="#8e8e93",ac="#ffffff",ac2="#2b2b30",fh="'Archivo Black'",fb="Inter",gf="Archivo+Black&family=Inter:wght@400;600",
 about=["Na Studio Liow Barber o foco é a sua imagem: corte, barba e acabamento pensados para quem quer sair daqui se sentindo melhor.","Atendimento por agendamento, direto pelo WhatsApp."],
 tags=["Corte","Barba","Acabamento","Agendamento online"]),
dict(
 slug="baruch",name="Baruch Barbearia",short="Baruch",bairro="Canadá",tel="(45) 99976-2523",wa="5545999762523",
 ig="baruchbarbeariaoficial",emb="eagle",kicker="Desde 2018 · Cascavel-PR",
 h1="Lugar onde coisas boas acontecem.",lead="Baruch Barbearia, desde 2018. Estilo levado a sério, para você e também para os pequenos: conheça a Baruch Kids.",
 addr="Bairro Canadá · Cascavel-PR",hours="",
 bg="#050505",fg="#f4f4f4",mut="#8a8a8a",ac="#e8e8e8",ac2="#222",fh="'Bebas Neue'",fb="Inter",gf="Bebas+Neue&family=Inter:wght@400;600",
 about=["Desde 2018, a Baruch é ponto de encontro de quem leva o visual a sério.","Tem espaço também para os pequenos: a Baruch Kids cuida do corte da criançada."],
 tags=["Corte","Barba","Baruch Kids","Agendamento"]),
dict(
 slug="casccavel",name="Barbearia Cascavel",short="Barbearia Cascavel",bairro="Brasília",tel="(45) 99989-2925",wa="5545999892925",
 ig="barbeariacascaveloficial",emb="shears",kicker="Tradição · Bairro Brasília",
 h1="Barbearia Cascavel.",lead="No bairro Brasília, em frente ao mercado Gatti. De segunda a sábado, o seu corte em boas mãos.",
 addr="Rua Vinícius de Moraes, 1126 · Brasília · Cascavel-PR (em frente ao mercado Gatti)",hours="Seg a sex: 9h às 21h · Sáb: 9h às 18h",
 bg="#0b0906",fg="#f3ead6",mut="#a39878",ac="#c9a24b",ac2="#2a2316",fh="'Playfair Display'",fb="Inter",gf="Playfair+Display:wght@700;900&family=Inter:wght@400;600",
 about=["Uma barbearia de bairro, com atendimento de segunda a sábado e horário estendido durante a semana.","Fica na Rua Vinícius de Moraes, 1126, em frente ao mercado Gatti."],
 tags=["Corte","Barba","Seg a sex até 21h","Sáb até 18h"]),
dict(
 slug="navalhas-sharp",name="Navalha's Sharp",short="Navalha's Sharp",bairro="Maria Luíza",tel="(45) 99902-2153",wa="5545999022153",
 ig="barbearianavalhassharp",emb="pole",kicker="Desde 2016 · Cascavel-PR",
 h1="Mais que aparência. É a primeira impressão.",lead="Excelência em cada detalhe. Há 10 anos cuidando da primeira impressão de Cascavel.",
 addr="Av. Carlos Gomes, 1919 · Cascavel-PR",hours="",
 bg="#0a0a0b",fg="#f6f6f6",mut="#9a9a9f",ac="#e63946",ac2="#1b1b20",fh="'Oswald'",fb="Inter",gf="Oswald:wght@500;700&family=Inter:wght@400;600",
 about=["Desde 2016, a Navalha's Sharp trabalha com um princípio: excelência em cada detalhe.","Além do corte e da barba, a casa oferece serviços extras."],
 tags=["Corte","Barba","Serviços extras","Desde 2016"]),
dict(
 slug="mazzo",name="Mazzo Barbearia",short="Mazzo Barbearia",bairro="Ciro Nardi",tel="(45) 99943-8696",wa="5545999438696",
 ig="mazzo_barbearia",emb="shears",kicker="Barbearia · Cascavel-PR",
 h1="Estilo com clima retrô.",lead="Barbearia para toda a família, com ambiente tranquilo, videogames e muito bom papo. Agende seu horário.",
 addr="R. Gen. Osório, 726 · Ciro Nardi · Cascavel-PR",hours="",
 bg="#0d0b09",fg="#f2ebe0",mut="#a59a8a",ac="#d9a441",ac2="#2a2118",fh="'Bebas Neue'",fb="Inter",gf="Bebas+Neue&family=Inter:wght@400;600",
 about=["Na Mazzo, o foco é o serviço com excelência e o conforto de um ambiente tranquilo para o cuidado masculino.","Atendimento para toda a família, por agendamento."],
 tags=["Corte","Barba","Para toda a família","Agendamento"]),
 dict(slug="zicartola",name="Barbearia Zicartola",short="Zicartola",bairro="Cascavel",tel="(45) 99134-3267",wa="5545991343267",ig="barbeariazicartola",emb="shears",kicker="Clube Zicartola · Cascavel-PR",
 h1="Visual sempre renovado.",lead="Clube Zicartola: cortes ilimitados e o visual sempre renovado, em duas unidades em Cascavel.",addr="Unidade Afonso Pena, 1709 · Unidade Vicente Machado, 1316 · Cascavel-PR",hours="",
 bg="#090e0b",fg="#efe9da",mut="#9aa596",ac="#7fae8a",ac2="#18241c",fh="'Playfair Display'",fb="Inter",gf="Playfair+Display:wght@400;600;700&family=Inter:wght@400;600",
 about=['Barbearia com duas unidades em Cascavel, uma na Afonso Pena e outra na Vicente Machado.', 'O Clube Zicartola oferece cortes ilimitados para quem quer manter o visual sempre em dia.'],tags=['Corte', 'Barba', 'Clube Zicartola', 'Duas unidades']),
 dict(slug="avalon",name="Avalon Barbearia",short="Avalon",bairro="Cascavel",tel="(45) 99935-9999",wa="5545999359999",ig="avalonbarbearia",emb="mA",kicker="Barbearia clássica · Cascavel-PR",
 h1="Barbearia clássica.",lead="Agende seu horário e sinta a diferença. Corte e barba no estilo clássico, em Cascavel.",addr="R. Eng. Rebouças, 2101 · Cascavel-PR",hours="",
 bg="#070707",fg="#f4f4f2",mut="#8c8c88",ac="#e6e6e1",ac2="#1c1c1c",fh="'Playfair Display'",fb="Inter",gf="Playfair+Display:wght@400;600;700&family=Inter:wght@400;600",
 about=['A Avalon é uma barbearia clássica de Cascavel, com foco em corte e barba bem feitos.', 'Agende seu horário e sinta a diferença.'],tags=['Corte', 'Barba', 'Estilo clássico', 'Agendamento']),
 dict(slug="forge-studio",name="Forge Studio Barber",short="Forge Studio",bairro="Cascavel",tel="(45) 99830-3488",wa="5545998303488",ig="forgestudiobarber",emb="shears",kicker="Barbearia · Visagismo masculino",
 h1="Estilo refinado. Presença marcante.",lead="Forge Studio: barbearia e visagismo masculino em Cascavel. Agende sua experiência.",addr="R. Dr. Sandino Erasmo de Amorim, 1628 · Cascavel-PR",hours="",
 bg="#0b0907",fg="#efe6d3",mut="#a09680",ac="#c29a4d",ac2="#221b11",fh="'Playfair Display'",fb="Inter",gf="Playfair+Display:wght@400;600;700&family=Inter:wght@400;600",
 about=['Barbearia e visagismo masculino em Cascavel, com atendimento pensado para valorizar o seu estilo.', 'Agende sua experiência.'],tags=['Corte', 'Barba', 'Visagismo', 'Kids']),
 dict(slug="zacka",name="Zacka Barber Shop",short="Zacka Barber Shop",bairro="Cascavel",tel="(45) 99102-3436",wa="5545991023436",ig="zackabarbershop",emb="pole",kicker="Desde 2021 · Cascavel-PR",
 h1="Barbearia de respeito.",lead="Zacka Barber Shop: barbearia de respeito em Cascavel, desde 2021. Eventos, kids e Dia do Noivo.",addr="R. Jorge Lacerda, 1075 · Cascavel-PR",hours="",
 bg="#090d19",fg="#f3f0e8",mut="#98a0b5",ac="#e03a3e",ac2="#151c33",fh="'Oswald'",fb="Inter",gf="Oswald:wght@400;600;700&family=Inter:wght@400;600",
 about=['Desde 2021, a Zacka Barber Shop atende com respeito e dedicação em Cascavel.', 'Além do corte e da barba, tem atendimento kids, eventos e o Dia do Noivo.'],tags=['Corte', 'Barba', 'Kids', 'Dia do Noivo']),
 dict(slug="area-vip",name="Barbearia Área VIP",short="Área VIP",bairro="Cascavel",tel="(45) 98840-8324",wa="5545988408324",ig="barbeariareavip",emb="mV",kicker="Barbearia · Clube VIP",
 h1="Seu corte VIP.",lead="Agende seu corte VIP e surpreenda-se! Conheça o Clube VIP da Área VIP, em Cascavel.",addr="R. Souza Naves, 3558 · Cascavel-PR",hours="",
 bg="#0a0a07",fg="#fafafa",mut="#9d9d92",ac="#ffd400",ac2="#1f1d0f",fh="'Bebas Neue'",fb="Inter",gf="Bebas+Neue:wght@400;600;700&family=Inter:wght@400;600",
 about=['A Área VIP é uma barbearia de Cascavel com o Clube VIP: planos para quem quer cuidar do visual com frequência.', 'Agende o seu corte VIP.'],tags=['Corte', 'Barba', 'Clube VIP', 'Agendamento']),
 dict(slug="queiroz",name="Barbearia Queiroz Coisa de Macho",short="Queiroz",bairro="Cascavel",tel="(45) 93300-2740",wa="5545933002740",ig="barbeariaqueiroz",emb="mQ",kicker="Coisa de Macho · Cascavel-PR",
 h1="Coisa de macho.",lead="Sua melhor escolha em barba, cabelo, bigode e cerveja, em Cascavel.",addr="R. Domiciano Theobaldo Bresolin, 291 · Cascavel-PR",hours="",
 bg="#0b0a09",fg="#f1ece4",mut="#9c9488",ac="#e0a030",ac2="#231d14",fh="'Oswald'",fb="Inter",gf="Oswald:wght@400;600;700&family=Inter:wght@400;600",
 about=['Na Queiroz, a escolha é completa: barba, cabelo, bigode e cerveja.', 'Venha conhecer.'],tags=['Barba', 'Cabelo', 'Bigode', 'Cerveja']),
 dict(slug="aguiar",name="Aguiar Barbearia",short="Aguiar",bairro="Coqueiral",tel="(45) 99828-1563",wa="5545998281563",ig="",emb="mA",kicker="Barbearia · Bairro Coqueiral",
 h1="Seu corte em boas mãos.",lead="Aguiar Barbearia, no bairro Coqueiral, em Cascavel. Chame no WhatsApp e agende seu horário.",addr="R. Francisco Bartinik, 262-370 · Coqueiral · Cascavel-PR",hours="",
 bg="#0a0c10",fg="#f0f2f5",mut="#8f98a6",ac="#5aa9e6",ac2="#161c26",fh="'Oswald'",fb="Inter",gf="Oswald:wght@400;600;700&family=Inter:wght@400;600",
 about=['A Aguiar Barbearia atende no bairro Coqueiral, em Cascavel.', 'Chame no WhatsApp e agende o seu horário.'],tags=['Corte', 'Barba', 'Agendamento', 'Coqueiral']),
 dict(slug="pitt",name="Pitt Barbeiros",short="Pitt Barbeiros",bairro="Maria Luíza",tel="(45) 99800-6136",wa="5545998006136",ig="",emb="mP",kicker="Barbearia · Maria Luíza",
 h1="Pitt Barbeiros.",lead="Barbearia na Av. Carlos Gomes, no bairro Maria Luíza, em Cascavel. Chame no WhatsApp e agende.",addr="Av. Carlos Gomes, 3901 · Maria Luíza · Cascavel-PR",hours="",
 bg="#09090a",fg="#f4f4f4",mut="#98989c",ac="#d4202f",ac2="#1e1e21",fh="'Bebas Neue'",fb="Inter",gf="Bebas+Neue:wght@400;600;700&family=Inter:wght@400;600",
 about=['A Pitt Barbeiros atende na Av. Carlos Gomes, no bairro Maria Luíza.', 'Chame no WhatsApp e agende o seu horário.'],tags=['Corte', 'Barba', 'Agendamento', 'Maria Luíza']),
 dict(slug="hungari",name="Barbearia Hungari",short="Hungari",bairro="Maria Luíza",tel="(45) 99934-2997",wa="5545999342997",ig="",emb="mH",kicker="Barbearia · Maria Luíza",
 h1="Corte com hora marcada.",lead="Barbearia Hungari, na Av. Carlos Gomes, no bairro Maria Luíza, em Cascavel. Chame no WhatsApp e agende seu horário.",addr="Av. Carlos Gomes, 2562 · Maria Luíza · Cascavel-PR",hours="",
 bg="#0b0b0d",fg="#f2f0ec",mut="#9a968f",ac="#c9a45c",ac2="#1a1814",fh="'Oswald'",fb="Inter",gf="Oswald:wght@400;600;700&family=Inter:wght@400;600",
 about=['A Barbearia Hungari atende na Av. Carlos Gomes, no bairro Maria Luíza.', 'Chame no WhatsApp e agende o seu horário.'],tags=['Corte', 'Barba', 'Agendamento', 'Maria Luíza']),
dict(slug="blitz",name="Blitz Barbearia",short="Blitz",bairro="Periolo",tel="(45) 99807-1779",wa="5545998071779",ig="",emb="shears",kicker="Barbearia · Periolo",
 h1="Corte com hora marcada.",lead="Blitz Barbearia, na Rua Guatemala, no bairro Periolo, em Cascavel. Chame no WhatsApp e agende seu horário.",addr="R. Guatemala, 885 · Periolo · Cascavel-PR",hours="",
 bg="#0b0b0d",fg="#f2f0ec",mut="#9a968f",ac="#c9a45c",ac2="#1a1814",fh="'Oswald'",fb="Inter",gf="Oswald:wght@400;600;700&family=Inter:wght@400;600",
 about=['A Blitz Barbearia atende na Rua Guatemala, no bairro Periolo.', 'Chame no WhatsApp e agende o seu horário.'],tags=['Corte', 'Barba', 'Agendamento', 'Periolo']),
dict(slug="cordova",name="Barbearia Cordova",short="Cordova",bairro="Neva",tel="(45) 99822-3969",wa="5545998223969",ig="",emb="shears",kicker="Barbearia · Neva",
 h1="Corte com hora marcada.",lead="Barbearia Cordova, na Rua Cuiabá, no bairro Neva, em Cascavel. Chame no WhatsApp e agende seu horário.",addr="R. Cuiabá, 3440 · Neva · Cascavel-PR",hours="",
 bg="#0b0b0d",fg="#f2f0ec",mut="#9a968f",ac="#c9a45c",ac2="#1a1814",fh="'Oswald'",fb="Inter",gf="Oswald:wght@400;600;700&family=Inter:wght@400;600",
 about=['A Barbearia Cordova atende na Rua Cuiabá, no bairro Neva.', 'Chame no WhatsApp e agende o seu horário.'],tags=['Corte', 'Barba', 'Agendamento', 'Neva']),
 dict(slug="executive-barber",name="Barbearia Executive Barber",short="Executive Barber",bairro="Centro",tel="(45) 99832-3262",wa="5545998323262",ig="executive_barber__",emb="mEx",kicker="Barbearia · Cascavel-PR",
 h1="Tempo, cuidado e estilo.",lead="Aqui você desacelera e se cuida. Corte e barba com padrão alto, em Cascavel.",addr="R. Rafael Pícoli, 996 · Centro · Cascavel-PR",hours="",
 bg="#0a0907",fg="#efe8dc",mut="#9a9285",ac="#b08d57",ac2="#201a12",fh="'Playfair Display'",fb="Inter",gf="Playfair+Display:wght@400;600;700&family=Inter:wght@400;600",
 about=['Na Executive Barber, o foco é o tempo e o cuidado: um lugar para desacelerar e se cuidar.', 'Corte e barba com padrão alto.'],tags=['Corte', 'Barba', 'Padrão alto', 'Agendamento']),
 dict(slug="blitz",name="Blitz Barbearia",short="Blitz Barbearia",bairro="Cascavel",tel="(45) 99807-1779",wa="5545998071779",ig="blitzbarbearia",emb="mB",kicker="Desde 2019 · Cascavel-PR",
 h1="Sua parada de estilo.",lead="Blitz Barbearia, desde 2019. Agende seu horário e chegue com estilo.",addr="R. Guatemala, 885 · Cascavel-PR",hours="",
 bg="#09091a",fg="#f1f0fa",mut="#9896b5",ac="#7c5cff",ac2="#17163a",fh="'Bebas Neue'",fb="Inter",gf="Bebas+Neue:wght@400;600;700&family=Inter:wght@400;600",
 about=['Desde 2019, a Blitz é a parada de estilo de quem passa por aqui.', 'Agende seu horário pelo WhatsApp.'],tags=['Corte', 'Barba', 'Desde 2019', 'Agendamento']),
 dict(slug="impact",name="Barbearia IMPACT",short="IMPACT",bairro="Centro",tel="(45) 99919-8170",wa="5545999198170",ig="impact_barber",emb="mI",kicker="Barbearia · Cascavel-PR",
 h1="Atendimento personalizado.",lead="Barbearia IMPACT: referência em atendimento personalizado, em Cascavel. Agende seu horário.",addr="Rua Paraná, 3033 · Térreo, Edifício Formato · Cascavel-PR",hours="",
 bg="#0a0a0a",fg="#f5f5f5",mut="#9b9b9b",ac="#e0262b",ac2="#211010",fh="'Bebas Neue'",fb="Inter",gf="Bebas+Neue:wght@400;600;700&family=Inter:wght@400;600",
 about=['A IMPACT é referência em atendimento personalizado em Cascavel.', 'Agende seu horário pelo WhatsApp.'],tags=['Corte', 'Barba', 'Atendimento personalizado', 'Agendamento']),
 dict(slug="master-barber",name="Master Barber Shop",short="Master Barber Shop",bairro="Cascavel",tel="(45) 99900-4211",wa="5545999004211",ig="masteerbarber",emb="mM",kicker="Barbearia · Cascavel-PR",
 h1="Master Barber Shop.",lead="Agendamentos e ordem de chegada. Agende já o seu horário.",addr="Av. Papagaios, 871 · Cascavel-PR",hours="Seg a sex: 9h às 20h · Sáb: 9h às 18h",
 bg="#090909",fg="#f2f2f2",mut="#9a9a9a",ac="#f2f2f2",ac2="#1d1d1d",fh="'Oswald'",fb="Inter",gf="Oswald:wght@400;600;700&family=Inter:wght@400;600",
 about=['A Master Barber Shop atende por agendamento e também por ordem de chegada.', 'Tem atendimento kids e tatuagem.'],tags=['Corte', 'Barba', 'Kids', 'Ordem de chegada']),
 dict(slug="elias",name="Elias Barbearia",short="Elias Barbearia",bairro="Cascavel",tel="(45) 99800-0970",wa="5545998000970",ig="eliasbarbeariacvel",emb="mEl",kicker="Barbearia · Cascavel-PR",
 h1="Atendimentos flexíveis.",lead="Elias Barbearia, na Rua Jorge Lacerda. Atendimento de segunda a sábado.",addr="R. Jorge Lacerda, 629 · Cascavel-PR",hours="Seg a sex: 8h às 20h · Sáb: 8h às 18h",
 bg="#0b0906",fg="#f4ece0",mut="#a39989",ac="#f08a1c",ac2="#241a0e",fh="'Oswald'",fb="Inter",gf="Oswald:wght@400;600;700&family=Inter:wght@400;600",
 about=['A Elias Barbearia atende na Rua Jorge Lacerda, de segunda a sábado.', 'Atendimentos flexíveis, pelo WhatsApp.'],tags=['Cortes', 'Barbas', 'Atendimentos flexíveis', 'Seg a sáb']),
 dict(slug="old-times",name="Barbearia Old Times",short="Old Times",bairro="Cascavel",tel="(45) 99829-9085",wa="5545998299085",ig="barbeariaoldtimes",emb="mO",kicker="Barbearia clássica · Cascavel-PR",
 h1="Uma legítima barbearia clássica.",lead="Preparada para os dias modernos. Agende seu horário pelo WhatsApp.",addr="R. Alcides da Costa Ribeiro, 238 · Cascavel-PR",hours="",
 bg="#0e0b08",fg="#f0e6d2",mut="#a39780",ac="#c8a876",ac2="#271f15",fh="'Playfair Display'",fb="Inter",gf="Playfair+Display:wght@400;600;700&family=Inter:wght@400;600",
 about=['A Old Times é uma barbearia clássica preparada para os dias modernos.', 'Agende seu horário pelo WhatsApp.'],tags=['Corte', 'Barba', 'Estilo clássico', 'Agendamento']),
 dict(slug="eduardo-passos",name="Barbearia Eduardo Passos",short="Eduardo Passos",bairro="Cascavel",tel="(45) 99103-7196",wa="5545991037196",ig="",emb="mP",kicker="Barbearia · Cascavel-PR",
 h1="Eduardo Passos Barbearia.",lead="Barbearia na R. Osvaldo Cruz, em Cascavel. Chame no WhatsApp e agende seu horário.",addr="R. Osvaldo Cruz, 2021 · Cascavel-PR",hours="",
 bg="#090b0d",fg="#f0f4f4",mut="#8f9a9a",ac="#4fb3a5",ac2="#14211f",fh="'Oswald'",fb="Inter",gf="Oswald:wght@400;600;700&family=Inter:wght@400;600",
 about=['A Barbearia Eduardo Passos atende na R. Osvaldo Cruz, em Cascavel.', 'Chame no WhatsApp e agende o seu horário.'],tags=['Corte', 'Barba', 'Agendamento', 'Cascavel']),
 dict(slug="jotas",name="Jota's Barbearia",short="Jota's Barbearia",bairro="Cascavel",tel="(45) 99935-7828",wa="5545999357828",ig="",emb="mJ",kicker="Barbearia · Cascavel-PR",
 h1="Jota's Barbearia.",lead="Barbearia na Av. Brasil, em Cascavel. Chame no WhatsApp e agende seu horário.",addr="Av. Brasil, 4417 · Cascavel-PR",hours="",
 bg="#0b0a0a",fg="#f6f3ec",mut="#9d9890",ac="#e8c547",ac2="#25220f",fh="'Bebas Neue'",fb="Inter",gf="Bebas+Neue:wght@400;600;700&family=Inter:wght@400;600",
 about=["A Jota's Barbearia atende na Av. Brasil, em Cascavel.", 'Chame no WhatsApp e agende o seu horário.'],tags=['Corte', 'Barba', 'Agendamento', 'Cascavel']),
 dict(slug="barber-beer-lago",name="Barber Beer Lago",short="Barber Beer Lago",bairro="Cascavel",tel="(45) 99121-5947",wa="5545991215947",ig="",emb="shears",kicker="Barbearia · Cascavel-PR",
 h1="Barber Beer Lago.",lead="Barbearia na Av. Rocha Pombo, em Cascavel. Chame no WhatsApp e agende seu horário.",addr="R. Rocha Pombo, 886 · Cascavel-PR",hours="",
 bg="#0c0a08",fg="#f4eee4",mut="#9e9585",ac="#d9a441",ac2="#261d0e",fh="'Bebas Neue'",fb="Inter",gf="Bebas+Neue:wght@400;600;700&family=Inter:wght@400;600",
 about=['A Barber Beer Lago atende na Rocha Pombo, em Cascavel.', 'Chame no WhatsApp e agende o seu horário.'],tags=['Corte', 'Barba', 'Agendamento', 'Cascavel']),
 dict(slug="catorze",name="Catorze Barbearia",short="Catorze Barbearia",bairro="Cascavel",tel="(45) 99964-0998",wa="5545999640998",ig="",emb="shears",kicker="Barbearia · Cascavel-PR",
 h1="Catorze Barbearia.",lead="Barbearia na R. da Amizade, em Cascavel. Chame no WhatsApp e agende seu horário.",addr="R. da Amizade, 754 · Cascavel-PR",hours="",
 bg="#090b0e",fg="#eef2f6",mut="#8d97a3",ac="#6aa6e0",ac2="#121c28",fh="'Oswald'",fb="Inter",gf="Oswald:wght@400;600;700&family=Inter:wght@400;600",
 about=['A Catorze Barbearia atende na R. da Amizade, em Cascavel.', 'Chame no WhatsApp e agende o seu horário.'],tags=['Corte', 'Barba', 'Agendamento', 'Cascavel']),
 dict(slug="eduardo-com",name="Eduardo.com Barbearia",short="Eduardo.com",bairro="Cascavel",tel="(45) 99979-5109",wa="5545999795109",ig="",emb="shears",kicker="Barbearia · Cascavel-PR",
 h1="Eduardo.com Barbearia.",lead="Barbearia na Av. Brasil, em Cascavel. Chame no WhatsApp e agende seu horário.",addr="Av. Brasil, 2962, sala 44 · Cascavel-PR",hours="",
 bg="#0b0b0d",fg="#f1f1f3",mut="#9a9aa3",ac="#c9a45c",ac2="#1c1810",fh="'Oswald'",fb="Inter",gf="Oswald:wght@400;600;700&family=Inter:wght@400;600",
 about=['A Eduardo.com Barbearia atende na Av. Brasil, em Cascavel.', 'Chame no WhatsApp e agende o seu horário.'],tags=['Corte', 'Barba', 'Agendamento', 'Cascavel']),
]
T='''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>{name} · Prévia Meridian</title>
<link href="https://fonts.googleapis.com/css2?family={gf}&display=swap" rel="stylesheet">
<style>:root{{--bg:{bg};--fg:{fg};--mut:{mut};--ac:{ac};--ac2:{ac2}}}
*{{box-sizing:border-box;margin:0;padding:0}}html{{scroll-behavior:smooth}}
body{{background:var(--bg);color:var(--fg);font:16px/1.65 {fb},system-ui,sans-serif;overflow-x:hidden}}
.top{{background:var(--ac);color:#000;text-align:center;font-size:12px;font-weight:600;padding:7px 14px;letter-spacing:.02em}}
nav{{position:sticky;top:0;z-index:9;display:flex;align-items:center;justify-content:space-between;padding:14px 24px;background:color-mix(in srgb,var(--bg) 85%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--ac2)}}
.logo{{display:flex;align-items:center;gap:12px;font-family:{fh},sans-serif;text-transform:uppercase;letter-spacing:.04em;font-size:1.05rem}}
.logo svg{{width:46px;height:34px;color:var(--ac)}}nav a.cta{{background:var(--ac);color:#000;padding:10px 18px;border-radius:999px;font-weight:700;font-size:14px;text-decoration:none}}
.hero{{min-height:82vh;display:flex;flex-direction:column;justify-content:center;padding:60px 24px;max-width:1100px;margin:auto;position:relative}}
.hero .emb{{position:absolute;right:-40px;top:50%;transform:translateY(-50%);width:min(60vw,520px);color:var(--ac);opacity:.09;pointer-events:none}}
.kick{{color:var(--ac);text-transform:uppercase;letter-spacing:.25em;font-size:12px;font-weight:600;margin-bottom:22px}}
h1{{font-family:{fh},sans-serif;font-size:clamp(2.6rem,9vw,6.4rem);line-height:.98;text-transform:uppercase;max-width:14ch;letter-spacing:-.01em}}
.lead{{margin-top:26px;max-width:46ch;color:var(--mut);font-size:1.12rem}}
.btns{{display:flex;gap:12px;flex-wrap:wrap;margin-top:34px}}.btn{{padding:15px 28px;border-radius:999px;font-weight:700;text-decoration:none;transition:.25s}}
.b1{{background:var(--ac);color:#000}}.b1:hover{{transform:translateY(-3px)}}.b2{{border:1px solid var(--mut);color:var(--fg)}}.b2:hover{{border-color:var(--ac);color:var(--ac)}}
.strip{{border-block:1px solid var(--ac2);overflow:hidden;white-space:nowrap;padding:16px 0;background:var(--ac2)}}
.strip div{{display:inline-block;animation:m 28s linear infinite;font-family:{fh},sans-serif;text-transform:uppercase;letter-spacing:.12em;color:var(--ac);font-size:1.1rem}}
@keyframes m{{to{{transform:translateX(-50%)}}}}
section{{max-width:1100px;margin:auto;padding:90px 24px}}
h2{{font-family:{fh},sans-serif;text-transform:uppercase;font-size:clamp(1.8rem,5vw,3rem);margin-bottom:28px}}
.grid{{display:grid;grid-template-columns:1.2fr 1fr;gap:48px;align-items:start}}.grid p{{color:var(--mut);margin-bottom:16px;font-size:1.05rem}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px}}
.card{{border:1px solid var(--ac2);background:linear-gradient(160deg,var(--ac2),transparent);border-radius:16px;padding:26px;transition:.3s}}.card:hover{{border-color:var(--ac);transform:translateY(-4px)}}
.card b{{font-family:{fh},sans-serif;text-transform:uppercase;font-size:1.2rem;display:block;margin-bottom:6px}}.card span{{color:var(--mut);font-size:14px}}
.note{{margin-top:18px;color:var(--mut);font-size:13px}}
.info{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}}.info div{{border:1px solid var(--ac2);border-radius:16px;padding:22px}}
.info small{{color:var(--ac);text-transform:uppercase;letter-spacing:.18em;font-size:11px;font-weight:600}}.info p{{margin-top:8px}}
.final{{text-align:center;padding:100px 24px;border-top:1px solid var(--ac2)}}.final h2{{max-width:16ch;margin:0 auto 26px}}
footer{{text-align:center;color:var(--mut);font-size:12px;padding:26px;border-top:1px solid var(--ac2)}}
.wa{{position:fixed;right:18px;bottom:18px;background:#25d366;color:#000;font-weight:700;padding:13px 20px;border-radius:999px;text-decoration:none;box-shadow:0 8px 24px #0008;z-index:10}}
.rv{{opacity:0;transform:translateY(24px);transition:.8s}}.rv.in{{opacity:1;transform:none}}
@media(max-width:760px){{.grid{{grid-template-columns:1fr}}section{{padding:60px 20px}}nav a.cta{{display:none}}}}</style></head><body>
<div class="top">Prévia criada pela Meridian · não é o site oficial de {name}</div>
<nav><div class="logo">{embs}<span>{short}</span></div><a class="cta" href="{wal}">Agendar</a></nav>
<header class="hero"><div class="emb">{embs}</div><div class="kick">{kicker}</div><h1>{h1}</h1><p class="lead">{lead}</p>
<div class="btns"><a class="btn b1" href="{wal}">Agendar pelo WhatsApp</a>{btn2}</div></header>
<div class="strip"><div>{strip}{strip}</div></div>
<section class="rv"><div class="grid"><div><h2>Sobre</h2>{about}</div><div><h2 style="font-size:1.3rem">O que você encontra</h2><div class="cards" style="grid-template-columns:1fr 1fr">{cards}</div></div></div>
<p class="note">Lista completa de serviços e valores será preenchida com as informações da própria barbearia.</p></section>
<section class="rv"><h2>Visite</h2><div class="info"><div><small>Endereço</small><p>{addr}</p></div>{hrs}<div><small>WhatsApp</small><p>{tel}</p></div><div><small>Mapa</small><p><a style="color:var(--ac)" href="{maps}">Abrir no Google Maps</a></p></div></div></section>
<section class="final rv"><h2>Pronto para o próximo corte?</h2><a class="btn b1" href="{wal}">Chamar no WhatsApp</a></section>
<footer>Prévia de demonstração · Meridian, sites e automações</footer>
<a class="wa" href="{wal}">WhatsApp</a>
<script>const o=new IntersectionObserver(e=>e.forEach(x=>x.isIntersecting&&x.target.classList.add('in')),{{threshold:.12}});document.querySelectorAll('.rv').forEach(e=>o.observe(e))</script></body></html>'''
for s in S:
    os.makedirs(s["slug"],exist_ok=True)
    wal=f'https://wa.me/{s["wa"]}'
    strip="".join(f'{E(t)} &nbsp;✦&nbsp; ' for t in s["tags"])*2
    hrs=f'<div><small>Horário</small><p>{E(s["hours"])}</p></div>' if s["hours"] else ""
    cards="".join(f'<div class="card"><b>{E(t)}</b></div>' for t in s["tags"])
    maps="https://www.google.com/maps/search/"+urllib.parse.quote(s["name"]+" Cascavel PR")
    d=dict(s);d.update(name=E(s["name"]),short=E(s["short"]),h1=E(s["h1"]),lead=E(s["lead"]),kicker=E(s["kicker"]),addr=E(s["addr"]),
      btn2=(f'<a class="btn b2" href="https://instagram.com/{s["ig"]}">@{s["ig"]}</a>' if s["ig"] else f'<a class="btn b2" href="{maps}">Ver no mapa</a>'),embs=EMB[s["emb"]],wal=wal,strip=strip,about="".join(f"<p>{E(p)}</p>" for p in s["about"]),cards=cards,hrs=hrs,maps=maps)
    open(f'{s["slug"]}/index.html',"w").write(T.format(**d))
