import os, html, json, urllib.parse
E=html.escape
# horas: índice 0=domingo ... 6=sábado; lista de (abre,fecha) em "HH:MM"
def H(d): return d
CAFES=[
dict(slug="delicie",art="cake",name="Deliciê Doceria e Cafeteria",short="Deliciê",city="Toledo-PR",
 tel="(45) 99971-8048",wa="5545999718048",ig="delicie_cafeteria",
 kicker="Doceria e cafeteria · Toledo-PR",h1="Que nossa doçura seja contagiante!",
 lead="Tortas, bolos, cafés e bebidas geladas no centro de Toledo. Passe para um café ou peça pelo iFood.",
 addr="R. Sarandi, 839 · Centro · Toledo-PR",q="-24.7230482,-53.7400084",
 hours={0:[],1:[("07:30","19:00")],2:[("07:30","19:00")],3:[("07:30","19:00")],4:[("07:30","19:00")],5:[("07:30","19:00")],6:[("07:30","19:00")]},
 bg="#fff7f4",card="#ffffff",fg="#3a2030",mut="#8a6b78",ac="#d4607f",ac2="#f7dfe6",dark="#3a2030",fh="Playfair Display",
 about=["A Deliciê é uma doceria e cafeteria no centro de Toledo, aberta de segunda a sábado.","O cardápio reúne cafés, bebidas quentes, tortas e bolos, frapês e sodas, além de eventos e do Café Orfeu."],
 items=[("☕","Cafés","Do expresso ao café Orfeu."),("🍰","Tortas e bolos","Para o café da tarde ou para presentear."),("🔥","Bebidas quentes","Para esquentar o dia."),("🧋","Frapê","Bebidas geladas e cremosas."),("🍹","Sodas","Refrescantes e coloridas."),("🎉","Eventos","Encomendas para ocasiões especiais.")],
 extra=("🛵","Peça pelo iFood","A Deliciê também atende por delivery no iFood.")),
dict(slug="brooklyn-cafe",art="cup",name="Brooklyn Café",short="Brooklyn Café",city="Toledo-PR",
 tel="(45) 99862-4128",wa="5545998624128",ig="brooklyn.cafee",
 kicker="Cafeteria · Centro de Toledo",h1="Um bom café, comidas gostosas e boa conversa.",
 lead="O Brooklyn Café é um lugar para se encontrar, pedir um café e ficar mais um pouco.",
 addr="Av. Deputado José Mendonça, 284 · Centro · Toledo-PR (antiga Siqueira Campos)",q="Av. Deputado José Mendonça 284, Toledo, PR",
 hours={0:[],1:[("08:30","19:30")],2:[("08:30","19:30")],3:[("08:30","19:30")],4:[("08:30","19:30")],5:[("08:30","19:30")],6:[("08:30","12:00"),("14:00","18:00")]},
 bg="#f5eee6",card="#fffaf4",fg="#2a1d15",mut="#7d6a5c",ac="#a2502c",ac2="#ecdccb",dark="#2a1d15",fh="Playfair Display",
 about=["No Brooklyn Café, a ideia é simples: um bom café, comidas gostosas e boa conversa.","A casa é conhecida no centro de Toledo e está no Instagram com a rotina da cafeteria, os bolos e os eventos."],
 items=[("☕","Cafés","O básico bem feito, todos os dias."),("🍽️","Comidas","Opções para o lanche e a refeição leve."),("🍰","Bolos","Para acompanhar o café."),("💬","Boa conversa","Um ambiente para ficar à vontade.")],
 extra=None),
dict(slug="stotte-cafe",art="cup",name="Støtte Café",short="Støtte Café",city="Novo Sarandi · Toledo-PR",
 tel="(45) 99857-4492",wa="5545998574492",ig="stotte_cafe",
 kicker="Cafeteria · Novo Sarandi, Toledo-PR",h1="Um lugar feito para sentir, pausar e aproveitar.",
 lead="Uma cafeteria no distrito de Novo Sarandi, em Toledo, para desacelerar com um bom café.",
 addr="Av. Mal. Castelo Branco, 1460 · Novo Sarandi · Toledo-PR",q="-24.5640179,-53.9059047",
 hours={0:[],1:[("14:00","19:00")],2:[("14:00","19:00")],3:[("14:00","19:00")],4:[("14:00","19:00")],5:[("08:00","11:00"),("14:00","19:00")],6:[("08:00","11:00"),("14:00","19:00")]},
 bg="#f4ede3",card="#fffaf2",fg="#2b2118",mut="#7e6d5c",ac="#7a5a3c",ac2="#e9dccb",dark="#2b2118",fh="Playfair Display",
 about=["A Støtte Café fica no distrito de Novo Sarandi, em Toledo, e foi pensada como um lugar para sentir, pausar e aproveitar.","Tem cardápio e combos, com atendimento à tarde de segunda a sábado e de manhã às sextas e sábados."],
 items=[("📖","Cardápio","Cafés e acompanhamentos da casa."),("🍪","Combos","Combinações para dividir ou para aproveitar sozinho."),("🤎","Clientes","Quem passa por aqui volta.")],
 extra=None),
dict(slug="docitare",art="cake",name="Docitare Doceria e Cafeteria",short="Docitare",city="Toledo-PR",
 tel="(45) 99993-0308",wa="5545999930308",ig="",
 kicker="Doceria e cafeteria · Centro de Toledo",h1="Doceria e cafeteria no centro de Toledo.",
 lead="Doces e café em um só lugar. Chame no WhatsApp e confira as opções do dia.",
 addr="R. Alm. Barroso, 2018 · Centro · Toledo-PR",q="-24.7316167,-53.7406915",
 hours={0:[],1:[("12:00","19:00")],2:[("12:00","19:00")],3:[("12:00","19:00")],4:[("12:00","19:00")],5:[("12:00","19:00")],6:[("12:00","17:00")]},
 bg="#fff5ee",card="#ffffff",fg="#3b2217",mut="#8c6c5c",ac="#c2573a",ac2="#f8e1d4",dark="#3b2217",fh="Playfair Display",
 about=["A Docitare é uma doceria e cafeteria no centro de Toledo.","O atendimento é a partir do meio-dia, de segunda a sábado."],
 items=[("🍰","Doces","Para adoçar o dia."),("☕","Café","Para acompanhar.")],
 extra=None),
 {'extra': ('🛵', 'Peça pelo Anota AI', 'Faça seu pedido online da cafeteria.', 'https://pedido.anota.ai/loja/anotaai-caf-no-bule-cafeteria'), 'hours': None, 'q': '-24.7206883,-53.7440714', 'slug': 'cafe-no-bule', 'art': 'cup', 'name': 'Café no Bule Cafeteria', 'short': 'Café no Bule', 'city': 'Toledo-PR', 'tel': '(45) 99933-5724', 'wa': '5545999335724', 'ig': 'cafenobuletoledo', 'kicker': 'Cafeteria · Shopping Panambi, Toledo-PR', 'h1': 'Seu cantinho favorito no Shopping Panambi.', 'lead': 'Cafés especiais, cappuccinos e tortas irresistíveis, no coração de Toledo.', 'addr': 'Shopping Panambi · R. Haroldo Hamilton, 478 · Centro · Toledo-PR', 'bg': '#f6efe4', 'card': '#fffaf1', 'fg': '#2a1d10', 'mut': '#80694f', 'ac': '#9a6a1f', 'ac2': '#ecdcc0', 'dark': '#2a1d10', 'fh': 'Playfair Display', 'about': ['O Café no Bule é um cantinho dentro do Shopping Panambi, em Toledo, com cafés especiais, cappuccinos e tortas.', 'Também recebe pedidos pelo Anota AI.'], 'items': [('☕', 'Cafés especiais', 'Grãos selecionados, preparados na hora.'), ('🥛', 'Cappuccinos', 'Cremosos, para qualquer hora.'), ('🍰', 'Tortas', 'Irresistíveis, segundo os clientes.')]},
 {'extra': None, 'hours': {0: [('16:00', '21:30')], 1: [('11:00', '21:30')], 2: [('11:00', '21:30')], 3: [('11:00', '21:30')], 4: [('11:00', '21:30')], 5: [('11:00', '21:30')], 6: [('11:00', '21:30')]}, 'q': None, 'slug': 'sabor-e-arte', 'art': 'cup', 'name': 'Sabor e Arte | Gelato e Café', 'short': 'Sabor e Arte', 'city': 'Medianeira-PR', 'tel': '(45) 99132-0365', 'wa': '5545991320365', 'ig': 'saborearte.gelatoecafe', 'kicker': 'Gelato e café · Medianeira-PR', 'h1': 'Onde o café encontra o gelato perfeito.', 'lead': 'Cafeteria e gelateria em Medianeira, para a tarde ou a noite.', 'addr': '', 'bg': '#f8f3ea', 'card': '#fffcf6', 'fg': '#2d2a26', 'mut': '#85796b', 'ac': '#d9692a', 'ac2': '#f6e2cf', 'dark': '#2d2a26', 'fh': 'Playfair Display', 'about': ['A Sabor e Arte reúne café e gelato em Medianeira.', 'Funciona de segunda a sábado até a noite, e aos domingos à tarde.'], 'items': [('🍨', 'Gelatos', 'Sabores para todos os gostos.'), ('☕', 'Cafés', 'Para acompanhar o gelato.'), ('🛍️', 'Leve para casa', 'Gelatos para levar.')]},
 {'extra': None, 'hours': {0: [], 1: [('07:00', '22:00')], 2: [('07:00', '22:00')], 3: [('07:00', '22:00')], 4: [('07:00', '22:00')], 5: [('07:00', '22:00')], 6: [('08:00', '12:00')]}, 'q': '-24.5578443,-54.0496558', 'slug': 'predio-roxo', 'art': 'cup', 'name': '199 Prédio Roxo · Café, Papelaria e Cowork', 'short': 'Prédio Roxo', 'city': 'Marechal Cândido Rondon-PR', 'tel': '(45) 99965-4500', 'wa': '5545999654500', 'ig': 'predioroxocafeteriaepapelaria', 'kicker': 'Café · Papelaria · Cowork', 'h1': 'Café, papelaria e presentes em um prédio roxo.', 'lead': 'Papelaria, presentes e utilidades, com café e espaço de cowork, em Marechal Cândido Rondon.', 'addr': 'R. Pres. Costa e Silva, 1411 · Centro · Marechal Cândido Rondon-PR', 'bg': '#f6f1fa', 'card': '#fffdff', 'fg': '#2a1745', 'mut': '#7d6896', 'ac': '#7b3fb0', 'ac2': '#e6d9f3', 'dark': '#2a1745', 'fh': 'Playfair Display', 'about': ['O 199 Prédio Roxo junta café, papelaria e cowork em um só lugar, no centro de Marechal Cândido Rondon.', 'Tem papelaria, presentes e utilidades, além de materiais e a volta às aulas.'], 'items': [('☕', 'Café', 'Para a pausa do dia.'), ('✏️', 'Papelaria', 'Materiais, presentes e utilidades.'), ('🎁', 'Presentes', 'Ideias para quem você gosta.'), ('💻', 'Cowork', 'Espaço para trabalhar com um café por perto.')]},
 {'extra': None, 'hours': None, 'q': '-24.5596346,-54.0756639', 'slug': 'pao-e-prosa', 'art': 'cup', 'name': 'Pão & Prosa Café e Padaria', 'short': 'Pão & Prosa', 'city': 'Marechal Cândido Rondon-PR', 'tel': '(45) 99972-2536', 'wa': '5545999722536', 'ig': 'pao_prosa_padaria', 'kicker': 'Café e padaria · Marechal Cândido Rondon-PR', 'h1': 'Ambiente acolhedor para relaxar.', 'lead': 'Ingredientes de qualidade e sabor incomparável, na Vila Gaúcha.', 'addr': 'Av. Rio Grande do Sul, 5761 · Vila Gaúcha · Marechal Cândido Rondon-PR', 'bg': '#f3efe6', 'card': '#fffdf8', 'fg': '#1f2a18', 'mut': '#6f7a62', 'ac': '#4f6b3c', 'ac2': '#dde6d1', 'dark': '#1f2a18', 'fh': 'Playfair Display', 'about': ['A Pão & Prosa é café e padaria em Marechal Cândido Rondon, com ambiente acolhedor para relaxar.', 'Trabalha com ingredientes de qualidade, cestas de café e café empresarial.'], 'items': [('☕', 'Cafés', 'Para o café da manhã ou da tarde.'), ('🍹', 'Drinks', 'Opções para variar.'), ('🍰', 'Tortas e bolos', 'Feitos com ingredientes de qualidade.'), ('🍦', 'Sorvetes', 'Para refrescar.'), ('🧺', 'Cestas de café', 'Para presentear.'), ('🏢', 'Café empresarial', 'Para a sua equipe.')]},
 {'extra': None, 'hours': {0: [], 1: [('08:00', '23:00')], 2: [('08:00', '23:00')], 3: [('08:00', '23:00')], 4: [('08:00', '23:00')], 5: [('08:00', '23:00')], 6: [('08:00', '23:00')]}, 'q': '-26.228436,-52.6724889', 'slug': 'letra-cafe', 'art': 'cup', 'name': 'Letra Café | Trattoria e Delivery', 'short': 'Letra Café', 'city': 'Pato Branco-PR', 'tel': '(46) 99141-9121', 'wa': '5546991419121', 'ig': 'letracafepb', 'kicker': 'Café, pizza e boas conversas · Pato Branco-PR', 'h1': 'Onde memórias antigas encontram novos aromas.', 'lead': 'O renascer de um café histórico, agora também com trattoria e delivery.', 'addr': 'R. Caramuru, 270 · Centro · Pato Branco-PR', 'bg': '#f4ece0', 'card': '#fffaf2', 'fg': '#2b1810', 'mut': '#86695a', 'ac': '#a0522d', 'ac2': '#ecd9c6', 'dark': '#2b1810', 'fh': 'Playfair Display', 'about': ['O Letra Café é o renascer de um café histórico de Pato Branco.', 'Café, pizza e boas conversas, com trattoria e delivery.'], 'items': [('☕', 'Café', 'O ponto de encontro de sempre.'), ('🍕', 'Pizza', 'Da trattoria para a sua mesa.'), ('🛵', 'Delivery', 'Peça sem sair de casa.'), ('💬', 'Boas conversas', 'Um lugar para ficar à vontade.')]},
 {'extra': None, 'hours': None, 'q': '-26.227335,-52.6647649', 'slug': 'lievito-cafe', 'art': 'cup', 'name': 'Lievito Café', 'short': 'Lievito Café', 'city': 'Pato Branco-PR', 'tel': '(46) 99110-1279', 'wa': '5546991101279', 'ig': 'lievito.cafe', 'kicker': 'Cafeteria · Pato Branco-PR', 'h1': 'O café da tarde mais aconchegante da cidade.', 'lead': 'Croissants artesanais que conquistam, bolos e café, de segunda a sexta à tarde.', 'addr': 'R. Iguaçu, 1279 · Centro · Pato Branco-PR', 'bg': '#fbf3e6', 'card': '#fffaf0', 'fg': '#3a2412', 'mut': '#8a6f55', 'ac': '#c07a2c', 'ac2': '#f4e2c6', 'dark': '#3a2412', 'fh': 'Playfair Display', 'about': ['O Lievito Café quer ser o café da tarde mais aconchegante de Pato Branco.', 'De segunda a sexta, das 14h às 19h, com croissants artesanais, bolos e café.'], 'items': [('🥐', 'Croissants artesanais', 'Que conquistam à primeira mordida.'), ('🍰', 'Bolos', 'Para acompanhar o café.'), ('☕', 'Café', 'Para a tarde ficar mais aconchegante.')]},
 {'extra': None, 'hours': {0: [], 1: [('08:00', '22:00')], 2: [('08:00', '22:00')], 3: [('08:00', '22:00')], 4: [('08:00', '22:00')], 5: [('08:00', '22:00')], 6: [('08:00', '12:00')]}, 'q': '-26.234096,-52.672303', 'slug': 'pato-cafe', 'art': 'cup', 'name': 'Pato Café Coffee Shop', 'short': 'Pato Café', 'city': 'Pato Branco-PR', 'tel': '(46) 99975-6589', 'wa': '5546999756589', 'ig': 'patocafepb', 'kicker': 'Coffee shop · Pato Branco-PR', 'h1': 'Cafés selecionados e doces fresquinhos.', 'lead': 'Doces artesanais e salgados sempre fresquinhos, no centro de Pato Branco.', 'addr': 'Av. Brasil, 21 · Centro · Pato Branco-PR', 'bg': '#f4f1e4', 'card': '#fffefa', 'fg': '#1b2e22', 'mut': '#6a7c6e', 'ac': '#3c7a4a', 'ac2': '#dbe9d5', 'dark': '#1b2e22', 'fh': 'Playfair Display', 'about': ['O Pato Café é um coffee shop no centro de Pato Branco, com cafés selecionados.', 'Os doces artesanais e os salgados saem sempre fresquinhos. Também atende empresas e entrega.'], 'items': [('☕', 'Cafés selecionados', 'Escolhidos com cuidado.'), ('🍰', 'Doces artesanais', 'Fresquinhos todo dia.'), ('🥪', 'Salgados', 'Para o lanche.'), ('🧊', 'Gelados', 'Para os dias quentes.'), ('🛵', 'Delivery', 'Chega até você.'), ('🏢', 'Para sua empresa', 'Café para a equipe.')]},
 {'extra': None, 'hours': {0: [('09:00', '12:00')], 1: [], 2: [('13:00', '23:00')], 3: [('13:00', '23:00')], 4: [('13:00', '23:00')], 5: [('13:00', '23:00')], 6: [('09:00', '23:00')]}, 'q': '-26.0774356,-53.0528469', 'slug': 'millo-caffe', 'art': 'cup', 'name': 'Millo Caffè Bistrô', 'short': 'Millo Caffè', 'city': 'Francisco Beltrão-PR', 'tel': '(46) 99981-6828', 'wa': '5546999816828', 'ig': 'millo_caffe', 'kicker': 'Café, brunch e jantar · Francisco Beltrão-PR', 'h1': 'Café, brunch e jantar.', 'lead': 'Um bistrô para o dia inteiro, com opção to go, em Francisco Beltrão.', 'addr': 'Av. Antônio de Paiva Cantelmo, 525 · Industrial · Francisco Beltrão-PR', 'bg': '#f6f0ea', 'card': '#fffcf8', 'fg': '#2a1216', 'mut': '#86666b', 'ac': '#7a2e3a', 'ac2': '#efd9d9', 'dark': '#2a1216', 'fh': 'Playfair Display', 'about': ['O Millo Caffè Bistrô serve café, brunch e jantar em Francisco Beltrão.', 'Tem também o balcão to go, de terça a sábado, das 8h às 23h.'], 'items': [('☕', 'Café', 'Do to go à mesa.'), ('🥞', 'Brunch', 'Para começar o dia sem pressa.'), ('🍝', 'Jantar', 'À noite, no bistrô.')]},
]

CUP='''<svg viewBox="0 0 320 300" class="ill" aria-hidden="true"><defs><linearGradient id="cg" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity=".82"/></linearGradient></defs>
<ellipse cx="160" cy="262" rx="120" ry="22" fill="#000" opacity=".12"/>
<ellipse cx="160" cy="246" rx="116" ry="26" fill="var(--ac2)" stroke="var(--ac)" stroke-width="3"/>
<ellipse cx="160" cy="242" rx="84" ry="16" fill="var(--card)" opacity=".7"/>
<path d="M82 118h156v54c0 44-30 72-78 72s-78-28-78-72z" fill="url(#cg)" stroke="var(--ac)" stroke-width="4"/>
<path d="M82 150h156" stroke="var(--ac)" stroke-width="10" opacity=".85"/>
<path d="M238 132c34-4 48 12 42 34-6 22-26 32-52 30" fill="none" stroke="var(--ac)" stroke-width="9" stroke-linecap="round"/>
<ellipse cx="160" cy="118" rx="78" ry="16" fill="var(--dark)"/>
<ellipse cx="160" cy="117" rx="62" ry="10" fill="#6b4226"/>
<path d="M130 112c10-6 22-6 30 0s20 6 30 0" fill="none" stroke="#c9996b" stroke-width="3" stroke-linecap="round" opacity=".8"/>
<g fill="none" stroke="var(--ac)" stroke-width="5" stroke-linecap="round" opacity=".55"><path class="st s1" d="M128 92c-14-16 12-26-2-44"/><path class="st s2" d="M160 88c-14-16 12-26-2-44"/><path class="st s3" d="M192 92c-14-16 12-26-2-44"/></g></svg>'''
CAKE='''<svg viewBox="0 0 320 300" class="ill" aria-hidden="true"><ellipse cx="160" cy="262" rx="124" ry="20" fill="#000" opacity=".12"/>
<ellipse cx="160" cy="244" rx="120" ry="26" fill="var(--ac2)" stroke="var(--ac)" stroke-width="3"/>
<path d="M70 196l180-44v62l-180 36z" fill="var(--card)" stroke="var(--ac)" stroke-width="4" stroke-linejoin="round"/>
<path d="M70 196l180-44" stroke="var(--ac)" stroke-width="4"/><path d="M70 214l180-44" stroke="var(--ac)" stroke-width="10" opacity=".35"/>
<path d="M70 196l70-92 110 48z" fill="var(--ac2)" stroke="var(--ac)" stroke-width="4" stroke-linejoin="round"/>
<path d="M84 180l60-72 6 14c10-4 14 10 22 8s14-14 24-8l8 10" fill="none" stroke="var(--ac)" stroke-width="5" stroke-linecap="round" opacity=".5"/>
<circle cx="176" cy="96" r="14" fill="var(--ac)"/><path d="M176 84c2-12 10-18 18-20" stroke="var(--dark)" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="171" cy="91" r="4" fill="#fff" opacity=".6"/></svg>'''
DIAS=["Domingo","Segunda-feira","Terça-feira","Quarta-feira","Quinta-feira","Sexta-feira","Sábado"]
T='''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>{name} · Prévia Meridian</title>
<link href="https://fonts.googleapis.com/css2?family={gf}:wght@500;700;900&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>:root{{--bg:{bg};--card:{card};--fg:{fg};--mut:{mut};--ac:{ac};--ac2:{ac2};--dark:{dark}}}
*{{box-sizing:border-box;margin:0;padding:0}}html{{scroll-behavior:smooth}}body{{background:var(--bg);color:var(--fg);font:16px/1.65 Inter,system-ui,sans-serif;overflow-x:hidden;padding-bottom:70px}}
.top{{background:var(--dark);color:#fff;text-align:center;font-size:12px;font-weight:600;padding:8px 14px}}
nav{{position:sticky;top:0;z-index:9;display:flex;align-items:center;justify-content:space-between;padding:14px 22px;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--ac2)}}
.logo{{font-family:'{fh}',serif;font-weight:900;font-size:1.25rem;color:var(--ac)}}nav ul{{display:flex;gap:22px;list-style:none;font-size:14px;font-weight:600}}nav a{{color:var(--fg);text-decoration:none}}nav a:hover{{color:var(--ac)}}
.pill{{display:inline-flex;align-items:center;gap:8px;background:var(--ac2);color:var(--dark);border-radius:999px;padding:7px 14px;font-size:13px;font-weight:600}}
.dot{{width:9px;height:9px;border-radius:50%;background:#aaa}}.open .dot{{background:#2fa84f;box-shadow:0 0 0 4px #2fa84f33}}
.hero{{max-width:1100px;margin:auto;padding:70px 22px 40px;display:grid;grid-template-columns:1.3fr 1fr;gap:40px;align-items:center}}
.kick{{color:var(--ac);text-transform:uppercase;letter-spacing:.2em;font-size:12px;font-weight:600;margin-bottom:18px}}
h1{{font-family:'{fh}',serif;font-weight:900;font-size:clamp(2.3rem,6.5vw,4.4rem);line-height:1.04;letter-spacing:-.01em}}
.lead{{margin-top:20px;color:var(--mut);font-size:1.12rem;max-width:48ch}}.btns{{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}}
.btn{{padding:14px 26px;border-radius:999px;font-weight:700;text-decoration:none;transition:.25s}}.b1{{background:var(--ac);color:#fff}}.b1:hover{{transform:translateY(-3px)}}.b2{{border:1.5px solid var(--ac);color:var(--ac)}}
.art{{position:relative;aspect-ratio:1;display:grid;place-items:center}}.art:before,.art:after{{content:'';position:absolute;border-radius:50%;border:1.5px solid var(--ac2)}}.art:before{{inset:2%;background:radial-gradient(circle at 50% 38%,var(--ac2),transparent 68%)}}.art:after{{inset:14%;border-style:dashed;border-color:var(--ac);opacity:.35;animation:spin 60s linear infinite}}@keyframes spin{{to{{transform:rotate(360deg)}}}}.ill{{position:relative;z-index:1;width:84%;height:auto;filter:drop-shadow(0 18px 18px #0002);animation:fl 6s ease-in-out infinite}}@keyframes fl{{50%{{transform:translateY(-8px)}}}}.st{{stroke-dasharray:60;animation:sm 3s ease-in-out infinite}}.s2{{animation-delay:.5s}}.s3{{animation-delay:1s}}@keyframes sm{{0%{{stroke-dashoffset:60;opacity:0}}40%{{opacity:.6}}100%{{stroke-dashoffset:-60;opacity:0}}}}.chip{{position:absolute;z-index:2;background:var(--card);border:1px solid var(--ac2);border-radius:999px;padding:8px 14px;font-size:12.5px;font-weight:600;box-shadow:0 8px 20px -8px #0003}}.c1{{left:-2%;bottom:16%}}.c2{{right:0;top:10%}}@media(prefers-reduced-motion:reduce){{.ill,.st,.art:after{{animation:none}}}}
section{{max-width:1100px;margin:auto;padding:70px 22px}}h2{{font-family:'{fh}',serif;font-weight:900;font-size:clamp(1.8rem,4.5vw,2.8rem);margin-bottom:26px}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:44px}}.two p{{color:var(--mut);margin-bottom:14px;font-size:1.05rem}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:16px}}
.card{{background:var(--card);border:1px solid var(--ac2);border-radius:20px;padding:24px;transition:.3s}}.card:hover{{transform:translateY(-4px);border-color:var(--ac)}}
.card i{{font-style:normal;font-size:2rem}}.card b{{display:block;font-family:'{fh}',serif;font-size:1.2rem;margin:8px 0 4px}}.card span{{color:var(--mut);font-size:14px}}
.banner{{margin-top:18px;background:var(--dark);color:#fff;border-radius:20px;padding:22px 26px;display:flex;gap:16px;align-items:center}}.banner i{{font-style:normal;font-size:2rem}}.banner span{{opacity:.8;font-size:14px}}
.note{{margin-top:16px;color:var(--mut);font-size:13px}}
table{{width:100%;border-collapse:collapse;background:var(--card);border-radius:18px;overflow:hidden;border:1px solid var(--ac2)}}td{{padding:13px 18px;border-bottom:1px solid var(--ac2)}}tr:last-child td{{border:0}}td:last-child{{text-align:right;font-weight:600}}tr.today{{background:var(--ac2)}}
iframe{{width:100%;height:340px;border:0;border-radius:20px;filter:saturate(.9)}}.addr{{margin-bottom:16px;font-weight:600}}
.final{{text-align:center;background:var(--dark);color:#fff;border-radius:28px;margin:0 22px 40px;padding:60px 22px;max-width:1056px;margin-inline:auto}}.final h2{{color:#fff}}
footer{{text-align:center;color:var(--mut);font-size:12px;padding:20px 22px 30px}}
.bar{{position:fixed;left:0;right:0;bottom:0;z-index:10;display:flex;gap:8px;padding:10px 12px;background:var(--bg);border-top:1px solid var(--ac2)}}.bar a{{flex:1;text-align:center;padding:12px 6px;border-radius:12px;font-weight:700;font-size:14px;text-decoration:none;background:var(--ac2);color:var(--dark)}}.bar a.w{{background:#25d366;color:#05230f}}
.rv{{opacity:0;transform:translateY(22px);transition:.8s}}.rv.in{{opacity:1;transform:none}}
@media(max-width:780px){{.logo{{white-space:nowrap;font-size:1.05rem}}.pill{{font-size:11.5px;padding:6px 10px;gap:6px;white-space:nowrap}}nav{{padding:12px 14px}}.hero,.two{{grid-template-columns:1fr}}.art{{max-width:300px;margin:auto;order:-1}}.c1{{left:0}}nav ul{{display:none}}.hero{{padding-top:40px}}}}</style></head><body>
<div class="top">Prévia criada pela Meridian · não é o site oficial de {name}</div>
<nav><div class="logo">{short}</div><ul><li><a href="#sobre">Sobre</a></li><li><a href="#cardapio">Cardápio</a></li>{hnav}<li><a href="#onde">Onde estamos</a></li></ul>{pill}</nav>
<header class="hero"><div><div class="kick">{kicker}</div><h1>{h1}</h1><p class="lead">{lead}</p>
<div class="btns"><a class="btn b1" href="{wal}">Falar no WhatsApp</a>{btn2}</div></div><div class="art">{art}<span class="chip c1">{chip1}</span><span class="chip c2">{chip2}</span></div></header>
<section id="sobre" class="rv"><div class="two"><div><h2>Sobre</h2>{about}</div><div><h2 style="font-size:1.3rem">Em resumo</h2><div class="grid" style="grid-template-columns:1fr 1fr"><div class="card"><b style="font-size:1rem">Onde</b><span>{city}</span></div><div class="card"><b style="font-size:1rem">Contato</b><span>{tel}</span></div></div></div></div></section>
<section id="cardapio" class="rv"><h2>O que você encontra</h2><div class="grid">{items}</div>{extra}<p class="note">O cardápio completo e os valores serão preenchidos com as informações da própria casa.</p></section>
{hsec}
{osec}
<div class="final rv"><h2>Vamos tomar um café?</h2><a class="btn b1" style="background:#fff;color:var(--dark)" href="{wal}">Chamar no WhatsApp</a></div>
<footer>Prévia de demonstração · Meridian, sites e automações</footer>
<div class="bar"><a href="tel:+{wa}">Ligar</a><a class="w" href="{wal}">WhatsApp</a><a href="{maps}">Como chegar</a></div>
<script>const H={hj};const o=new IntersectionObserver(e=>e.forEach(x=>x.isIntersecting&&x.target.classList.add('in')),{{threshold:.1}});document.querySelectorAll('.rv').forEach(e=>o.observe(e));
if(H){{const n=new Date(new Date().toLocaleString('en-US',{{timeZone:'America/Sao_Paulo'}}));const d=n.getDay(),m=n.getHours()*60+n.getMinutes();const p=s=>{{const[a,b]=s.split(':');return +a*60+ +b}};
document.querySelectorAll('#tb tr')[d].classList.add('today');let open=false,txt='Fechado agora';for(const[a,b]of H[d]){{if(m>=p(a)&&m<p(b)){{open=true;txt='Aberto agora · fecha às '+b}}else if(m<p(a)&&!open&&txt==='Fechado agora'){{txt='Fechado · abre às '+a}}}}
document.getElementById('stt').textContent=txt;if(open)document.getElementById('st').classList.add('open')}}</script></body></html>'''
for c in CAFES:
    os.makedirs(c["slug"],exist_ok=True)
    HRS=c["hours"]
    rows=("".join("<tr><td>%s</td><td>%s</td></tr>"%(DIAS[i],(" e ".join(f"{a} às {b}" for a,b in HRS[i]) or "Fechado")) for i in range(7)) if HRS else "")
    hsec=('<section id="horarios" class="rv"><h2>Horários</h2><table id="tb">'+rows+'</table></section>') if HRS else ""
    hnav=('<li><a href="#horarios">Horários</a></li>') if HRS else ""
    pill=('<span class="pill" id="st"><span class="dot"></span><span id="stt">Horários</span></span>') if HRS else ""
    osec=('<section id="onde" class="rv"><h2>Onde estamos</h2><p class="addr">'+E(c["addr"])+'</p><iframe loading="lazy" src="https://www.google.com/maps?q='+urllib.parse.quote(c["q"])+'&z=16&output=embed" title="Mapa"></iframe><div class="btns"><a class="btn b2" href="'+("https://www.google.com/maps/search/"+urllib.parse.quote(c["name"]+" "+c["city"]))+'">Abrir rota no Google Maps</a></div></section>') if c.get("q") else '<section id="onde" class="rv"><h2>Onde estamos</h2><p class="addr">'+E(c["city"])+'</p><div class="btns"><a class="btn b2" href="https://www.google.com/maps/search/'+urllib.parse.quote(c["name"]+" "+c["city"])+'">Ver no Google Maps</a></div></section>'
    items="".join(f'<div class="card"><i>{i}</i><b>{E(t)}</b><span>{E(d)}</span></div>' for i,t,d in c["items"])
    extra=((f'<a class="banner" style="text-decoration:none" href="{c["extra"][3]}">' if len(c["extra"])>3 else '<div class="banner">')+f'<i>{c["extra"][0]}</i><div><b>{E(c["extra"][1])}</b><br><span>{E(c["extra"][2])}</span></div>'+('</a>' if len(c["extra"])>3 else '</div>')) if c["extra"] else ""
    wal=f'https://wa.me/{c["wa"]}'
    maps="https://www.google.com/maps/search/"+urllib.parse.quote(c["name"]+" Toledo PR")
    btn2=f'<a class="btn b2" href="https://instagram.com/{c["ig"]}">@{c["ig"]}</a>' if c["ig"] else f'<a class="btn b2" href="{maps}">Ver no mapa</a>'
    d=dict(c);d.update(name=E(c["name"]),short=E(c["short"]),kicker=E(c["kicker"]),h1=E(c["h1"]),lead=E(c["lead"]),addr=E(c["addr"]),city=E(c["city"]),
      gf=c["fh"].replace(" ","+"),about="".join(f"<p>{E(p)}</p>" for p in c["about"]),items=items,extra=extra,rows=rows,wal=wal,maps=maps,btn2=btn2,
      mq=urllib.parse.quote(c.get("q") or ""),hsec=hsec,hnav=hnav,pill=pill,osec=osec,art=(CAKE if c["art"]=="cake" else CUP),chip1=E(c["city"]),chip2=("Aberto %d dias por semana"%sum(1 for v in c["hours"].values() if v)) if c["hours"] else ("@"+c["ig"] if c["ig"] else "Chame no WhatsApp"),hj=(json.dumps({k:v for k,v in c["hours"].items()}) if c["hours"] else "null"))
    d.pop("hours");d.pop("ig");d.pop("art_k",None)
    open(f'{c["slug"]}/index.html',"w").write(T.format(**d))
