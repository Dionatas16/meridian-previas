import os, html
B=[
 ("studio-liow","Studio Liow Barber","São Cristóvão","(45) 99829-4321","5545998294321","R. Paranaguá, 3062 - São Cristóvão, Cascavel - PR"),
 ("baruch","Baruch Barbearia","Canadá","(45) 99976-2523","5545999762523",""),
 ("casccavel","Casccavel","Brasília","(45) 99989-2925","5545999892925",""),
 ("navalhas-sharp","Navalha's Sharp","Maria Luíza","(45) 99902-2153","5545999022153",""),
]
T='''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>{n} · Prévia Meridian</title>
<style>:root{{--bg:#0f0f10;--fg:#f3f1ec;--mut:#a29d93;--ac:#c9a45c;--card:#19191b}}
*{{box-sizing:border-box;margin:0}}body{{background:var(--bg);color:var(--fg);font:16px/1.6 system-ui,sans-serif}}
.bar{{background:var(--ac);color:#111;text-align:center;padding:8px 16px;font-size:13px;font-weight:600}}
section{{max-width:860px;margin:0 auto;padding:56px 20px}}
h1{{font-size:clamp(2.2rem,8vw,4rem);line-height:1.05;letter-spacing:-.02em}}h2{{font-size:1.4rem;margin-bottom:14px;color:var(--ac)}}
p{{color:var(--mut)}}.hero{{padding-top:90px}}.btn{{display:inline-block;margin-top:24px;background:var(--ac);color:#111;padding:14px 26px;border-radius:999px;font-weight:700;text-decoration:none}}
.card{{background:var(--card);border:1px dashed #3a3a3d;border-radius:14px;padding:22px}}
footer{{text-align:center;color:var(--mut);font-size:13px;padding:30px 20px;border-top:1px solid #222}}</style></head><body>
<div class="bar">Prévia criada pela Meridian · não é o site oficial de {n}</div>
<section class="hero"><p>Barbearia · {b}, Cascavel-PR</p><h1>{n}</h1>
<p style="margin-top:14px;max-width:520px">Agende seu horário direto pelo WhatsApp.</p>
<a class="btn" href="https://wa.me/{w}">Chamar no WhatsApp</a></section>
<section><h2>Serviços e preços</h2><div class="card"><p>Esta área será preenchida com os serviços e valores reais de {n}, enviados pela própria barbearia.</p></div></section>
<section><h2>Galeria</h2><div class="card"><p>Espaço para as fotos reais do trabalho e do ambiente.</p></div></section>
<section><h2>Onde estamos</h2><p>{loc}</p><p>WhatsApp: {t}</p></section>
<footer>Prévia de demonstração · Meridian — sites e automações</footer></body></html>'''
for s,n,b,t,w,a in B:
    os.makedirs(s,exist_ok=True)
    loc=html.escape(a) if a else f"Bairro {b}, Cascavel - PR"
    open(f"{s}/index.html","w").write(T.format(n=html.escape(n),b=b,t=t,w=w,loc=loc))
