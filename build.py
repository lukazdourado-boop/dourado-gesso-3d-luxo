# -*- coding: utf-8 -*-
"""Gera o site Dourado Gesso 3D (luxo). Rode: python build.py
O e-mail de contato é lido da variável de ambiente DOURADO_EMAIL (não fica gravado neste arquivo).
Para mudar preço, telefone ou domínio, edite só o bloco CONFIG."""
import os, html, datetime, json
from urllib.parse import quote
from articles import ARTIGOS

# ===================== CONFIG =====================
PRECO_M2 = 90                       # valor do m² (R$) usado na calculadora
WHATS = "5561999212484"             # (61) 99921-2484, número do link do Instagram
WHATS_FMT = "(61) 99921-2484"
EMAIL = os.environ.get("DOURADO_EMAIL", "").strip()
TEM_EMAIL = bool(EMAIL)
INSTA = "douradogesso3d"
SITE_URL = os.environ.get("DOURADO_URL", "https://lukazdourado-boop.github.io/dourado-gesso-3d-luxo").rstrip("/")
NOME = "Dourado Gesso 3D"
HOJE = "2026-12-10"
# ==================================================

OUT = os.path.dirname(os.path.abspath(__file__))
e = html.escape
WA = f"https://wa.me/{WHATS}"
IG = f"https://www.instagram.com/{INSTA}/"

def wa(msg):
    return f"{WA}?text={quote(msg)}"

ICON_IG = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5.2"/><circle cx="12" cy="12" r="4.1"/><circle cx="17.4" cy="6.6" r="1" fill="currentColor" stroke="none"/></svg>'
ICON_WA = '<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M12.04 2a9.9 9.9 0 0 0-8.4 15.1L2 22l5.04-1.6A9.9 9.9 0 1 0 12.04 2Zm0 18.1a8.2 8.2 0 0 1-4.2-1.15l-.3-.18-3 .95.98-2.9-.2-.3a8.2 8.2 0 1 1 6.72 3.58Zm4.5-6.15c-.25-.12-1.46-.72-1.69-.8-.22-.09-.39-.13-.55.12-.17.25-.64.8-.78.96-.14.17-.29.19-.54.06a6.7 6.7 0 0 1-3.3-2.9c-.25-.43.25-.4.72-1.33.08-.16.04-.3-.02-.43-.06-.12-.55-1.33-.76-1.82-.2-.48-.4-.41-.55-.42h-.47c-.17 0-.43.06-.65.3-.22.25-.86.84-.86 2.05s.88 2.38 1 2.55c.12.16 1.73 2.64 4.2 3.7 1.56.67 2.17.73 2.95.6.47-.07 1.46-.6 1.67-1.17.2-.58.2-1.07.14-1.18-.06-.1-.22-.16-.47-.28Z"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/></svg>'
ICON_PIN = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'

NAV = [("Início", "index.html#inicio"), ("Modelos", "index.html#modelos"), ("Serviços", "index.html#servicos"),
       ("Calculadora", "index.html#calculadora"), ("Sobre", "index.html#sobre"), ("Blog", "blog/index.html"), ("Contato", "index.html#contato")]

def head(titulo, desc, root="", path="", extra="", og_img="img/sala-tv.webp", tipo="website"):
    url = f"{SITE_URL}/{path}"
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#05070c">
<meta property="og:type" content="{tipo}">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="{NOME}">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/{og_img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{root}img/favicon.png">
<link rel="apple-touch-icon" href="{root}img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}estilo.css">
{extra}
</head>
<body class="{'pg-int' if root else 'pg-home'}">
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
"""

def topo(root=""):
    links = "".join(f'<a href="{root}{h}">{t}</a>' for t, h in NAV)
    return f"""<header class="topo" id="topo">
  <div class="wrap topo-in">
    <a class="marca" href="{root}index.html" aria-label="{NOME} - página inicial">
      <img src="{root}img/logo-marca.png" alt="" width="44" height="52">
      <span><b>DOURADO</b><small>GESSO 3D</small></span>
    </a>
    <nav class="menu" id="menu" aria-label="Principal">{links}
      <a class="btn btn-ouro menu-cta" href="{wa('Olá! Vim pelo site e gostaria de um orçamento de gesso 3D.')}" target="_blank" rel="noopener">Orçamento</a>
    </nav>
    <button class="burger" id="burger" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu"><i></i><i></i></button>
  </div>
</header>
<main id="conteudo">
"""

def rodape(root=""):
    return f"""</main>
<footer class="rodape">
  <div class="wrap rodape-grid">
    <div>
      <a class="marca marca-rod" href="{root}index.html"><img src="{root}img/logo-marca.png" alt="" width="44" height="52"><span><b>DOURADO</b><small>GESSO 3D</small></span></a>
      <p class="mut">Gesso 3D, ripados e painéis decorativos com acabamento de alto padrão. Novo Gama (GO), atendendo todo o Distrito Federal e Entorno.</p>
      <div class="redes">
        <a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram @{INSTA}">{ICON_IG}</a>
        <a href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{ICON_WA}</a>
        {(f'<a href="mailto:{EMAIL}" aria-label="E-mail">{ICON_MAIL}</a>' if TEM_EMAIL else "")}
      </div>
    </div>
    <div>
      <h4>Navegação</h4>
      <a href="{root}index.html#modelos">Modelos</a><a href="{root}index.html#servicos">Serviços</a><a href="{root}index.html#calculadora">Calculadora</a><a href="{root}index.html#sobre">Sobre</a><a href="{root}blog/index.html">Blog</a><a href="{root}index.html#contato">Contato</a>
    </div>
    <div>
      <h4>Legal</h4>
      <a href="{root}politica-de-privacidade.html">Política de Privacidade</a><a href="{root}termos-de-uso.html">Termos de Uso</a><a href="{root}politica-de-cookies.html">Política de Cookies</a>
    </div>
    <div>
      <h4>Contato</h4>
      <a href="{WA}" target="_blank" rel="noopener">{WHATS_FMT}</a>{(f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if TEM_EMAIL else "")}<a href="{IG}" target="_blank" rel="noopener">@{INSTA}</a>
    </div>
  </div>
  <div class="wrap rodape-fim"><span>© {HOJE[:4]} {NOME}. Todos os direitos reservados.</span><span>Novo Gama, GO · Atendemos todo o DF e Entorno</span></div>
</footer>
<div class="flutuantes">
  <a class="fl fl-ig" href="{IG}" target="_blank" rel="noopener" aria-label="Siga no Instagram">{ICON_IG}</a>
  <a class="fl fl-wa" href="{wa('Olá! Vim pelo site e gostaria de um orçamento de gesso 3D.')}" target="_blank" rel="noopener" aria-label="Chamar no WhatsApp">{ICON_WA}</a>
</div>
<div class="cookie" id="cookie" hidden>
  <p>Usamos apenas armazenamento essencial para o funcionamento do site. Veja a <a href="{root}politica-de-cookies.html">Política de Cookies</a> e a <a href="{root}politica-de-privacidade.html">Política de Privacidade</a>.</p>
  <button class="btn btn-ouro" id="cookie-ok" type="button">Entendi</button>
</div>
<script src="{root}app.js" defer></script>
</body>
</html>
"""

def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

# ---------------------------------------------------------------- HOME
FAQ = [
    ("O que é o gesso 3D?", "É um revestimento decorativo feito de placas de gesso moldadas com relevos geométricos ou orgânicos. As placas são coladas na parede e criam um efeito de profundidade que muda com a luz do ambiente."),
    ("Quanto custa o gesso 3D por metro quadrado?", f"Trabalhamos com valor de referência de R$ {PRECO_M2},00 por m² para a instalação. Use a calculadora do site para ter uma estimativa. O valor final é confirmado depois de avaliar fotos ou medidas do ambiente."),
    ("Vocês atendem em quais regiões?", "Em todo o Distrito Federal e Entorno, incluindo Novo Gama, Valparaíso, Luziânia, Águas Lindas, Santo Antônio do Descoberto, Brasília, Taguatinga, Ceilândia e Gama."),
    ("Quanto tempo leva a instalação?", "Depende da metragem e do modelo. Uma parede de sala costuma ser instalada em poucos dias, incluindo preparo da base, fixação, rejunte e acabamento. Informamos o prazo no orçamento."),
    ("Posso pintar o gesso 3D?", "Sim. As peças recebem pintura em qualquer cor, o que permite combinar com a decoração. Também é possível deixar o gesso branco natural."),
    ("O gesso 3D pode ser instalado em área molhada?", "Não recomendamos em áreas úmidas ou externas sem proteção, porque o gesso absorve umidade. Ele é indicado para salas, quartos, escritórios, recepções e halls."),
    ("Como peço um orçamento?", f"Pelo WhatsApp {WHATS_FMT}, pelo formulário de contato ou usando a calculadora e enviando o resultado direto para nós."),
]

def home():
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    biz_ld = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": NOME,
        "description": "Instalação de gesso 3D, ripados e painéis decorativos em Brasília, Distrito Federal e Entorno.",
        "url": SITE_URL + "/", "image": SITE_URL + "/img/sala-tv.webp", "logo": SITE_URL + "/img/logo-marca.png",
        "telephone": "+" + WHATS, "sameAs": [IG],
        "address": {"@type": "PostalAddress", "addressLocality": "Novo Gama", "addressRegion": "GO", "addressCountry": "BR"},
        "areaServed": [{"@type": "AdministrativeArea", "name": "Distrito Federal"}, {"@type": "AdministrativeArea", "name": "Entorno do Distrito Federal"}],
        "priceRange": "$$"}
    ld = f'<script type="application/ld+json">{json.dumps(biz_ld, ensure_ascii=False)}</script>\n<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>'
    h = head("Gesso 3D em Brasília e Entorno | Dourado Gesso 3D",
             "Gesso 3D, ripados e painéis decorativos de alto padrão em Brasília, Novo Gama e todo o DF e Entorno. Calcule seu orçamento online e peça pelo WhatsApp.",
             extra=ld, path="")
    h += topo()
    faq_html = "".join(f'<details class="faq-i"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)
    posts = "".join(f"""<a class="post-card rv" href="blog/{a['slug']}.html"><div class="post-img"><img src="{a['img']}" alt="{e(a['alt'])}" loading="lazy" width="600" height="400"></div><div class="post-tx"><span class="tag">{e(a['cat'])}</span><h3>{e(a['titulo'])}</h3><p>{e(a['resumo'])}</p><span class="mais">Ler artigo →</span></div></a>""" for a in ARTIGOS[:3])
    h += f"""
<section class="hero" id="inicio">
  <div class="hero-bg"><img src="img/sala-tv.webp" alt="Sala moderna com parede de gesso 3D iluminada por LED embutido atrás da TV" fetchpriority="high" width="1672" height="941"></div>
  <div class="hero-fx" aria-hidden="true"></div>
  <div class="wrap hero-in">
    <p class="chip"><i></i> Atendemos todo o DF e Entorno</p>
    <h1>Paredes de gesso 3D que viram <em>experiência</em></h1>
    <p class="lead">Relevo, luz e acabamento de alto padrão para transformar a sua sala em um ambiente que impressiona. Instalação em Brasília, Novo Gama e região.</p>
    <div class="hero-cta">
      <a class="btn btn-ouro" href="#calculadora">Calcular meu orçamento</a>
      <a class="btn btn-linha" href="{wa('Olá! Vim pelo site e gostaria de um orçamento de gesso 3D.')}" target="_blank" rel="noopener">{ICON_WA} Falar no WhatsApp</a>
    </div>
    <ul class="hero-fatos">
      <li><b>R$ {PRECO_M2}<small>/m²</small></b><span>Valor de referência</span></li>
      <li><b>1 ano+</b><span>De experiência</span></li>
      <li><b>DF + Entorno</b><span>Área de atendimento</span></li>
    </ul>
  </div>
  <div class="hud" aria-hidden="true"><span class="hud-d"></span><div><b>Modelo Diamante</b><small>LED embutido · acabamento branco</small></div></div>
  <a class="rolar" href="#modelos" aria-label="Rolar para baixo"><span></span></a>
</section>

<div class="faixa" aria-hidden="true"><div class="faixa-in"><span>Gesso 3D</span><span>Ripados</span><span>Painéis decorativos</span><span>Iluminação embutida</span><span>Pétalas</span><span>Mini Colina</span><span>Diamante</span><span>Gesso 3D</span><span>Ripados</span><span>Painéis decorativos</span><span>Iluminação embutida</span><span>Pétalas</span><span>Mini Colina</span><span>Diamante</span></div></div>

<section class="sec" id="modelos">
  <div class="wrap">
    <header class="sec-h rv"><p class="eyebrow">// Coleção</p><h2>Escolha o relevo da <em>sua parede</em></h2><p class="mut">Cada peça é moldada em gesso e instalada com precisão. A luz faz o resto.</p></header>
    <div class="modelos">
      <article class="modelo rv">
        <div class="modelo-img"><img src="img/petalas-parede.webp" alt="Parede revestida com gesso 3D modelo Pétalas em corredor" loading="lazy" width="1000" height="1000"></div>
        <div class="modelo-tx"><span class="num">01</span><h3>Pétalas</h3><p>Relevo que lembra uma flor, com curvas suaves e muito jogo de luz e sombra. Clássico atemporal para sala, hall e cabeceira.</p><a class="mais" href="{wa('Olá! Tenho interesse no modelo Pétalas de gesso 3D.')}" target="_blank" rel="noopener">Quero este modelo →</a></div>
      </article>
      <article class="modelo rv">
        <div class="modelo-img"><img src="img/colinas.webp" alt="Parede com gesso 3D modelo Mini Colina em tom cinza" loading="lazy" width="1000" height="1000"></div>
        <div class="modelo-tx"><span class="num">02</span><h3>Mini Colina</h3><p>Facetas compactas que lembram pequenas colinas. Textura marcante e elegante, que ganha profundidade com a iluminação certa.</p><a class="mais" href="{wa('Olá! Tenho interesse no modelo Mini Colina de gesso 3D.')}" target="_blank" rel="noopener">Quero este modelo →</a></div>
      </article>
      <article class="modelo rv">
        <div class="modelo-img"><img src="img/diamante-jantar.webp" alt="Sala de jantar com parede de gesso 3D modelo Diamante" loading="lazy" width="896" height="1000"></div>
        <div class="modelo-tx"><span class="num">03</span><h3>Diamante</h3><p>Facetas em estrela que refletem a luz de formas diferentes ao longo do dia. Ótimo para painel de TV e salas de jantar.</p><a class="mais" href="{wa('Olá! Tenho interesse no modelo Diamante de gesso 3D.')}" target="_blank" rel="noopener">Quero este modelo →</a></div>
      </article>
    </div>
    <div class="bento rv">
      <figure class="b1"><img src="img/sala-sofa.webp" alt="Sala de estar com parede de gesso 3D branca atrás do sofá e spots de luz" loading="lazy" width="1000" height="1000"><figcaption>Sala de estar</figcaption></figure>
      <figure class="b2"><img src="img/petalas-hero.webp" alt="Parede de gesso 3D Pétalas com iluminação de LED" loading="lazy" width="1254" height="1254"><figcaption>Pétalas com LED</figcaption></figure>
      <figure class="b3"><img src="img/petalas-verde.webp" alt="Gesso 3D Pétalas com pintura verde" loading="lazy" width="941" height="941"><figcaption>Pintura sob medida</figcaption></figure>
    </div>
    <div class="peca-faixa rv">
      <img src="img/pecas-petalas.webp" alt="Peças de gesso 3D modelo Pétalas prontas para instalação" loading="lazy" width="941" height="1672">
      <div><p class="eyebrow">// Peça por peça</p><h3>Gesso moldado com cuidado</h3><p>Cada placa é produzida com acabamento uniforme, bordas bem definidas e relevo preciso. Isso garante encaixe perfeito na parede e um resultado que impressiona de perto e de longe.</p><p>Também fazemos o acabamento colorido: a mesma parede pode ganhar tons como verde, grafite ou areia, combinando com a sua decoração.</p></div>
    </div>
  </div>
</section>

<section class="sec sec-esc" id="servicos">
  <div class="wrap">
    <header class="sec-h rv"><p class="eyebrow">// Serviços</p><h2>O que fazemos</h2></header>
    <div class="servicos">
      <article class="serv rv"><span class="serv-n">01</span><h3>Gesso 3D</h3><p>Revestimento de paredes com placas em alto relevo, rejunte e acabamento. Ideal para a parede principal da sala.</p></article>
      <article class="serv rv"><span class="serv-n">02</span><h3>Ripados</h3><p>Ripas decorativas que trazem calor e elegância, ótimas para painéis de TV, cabeceiras e divisórias.</p></article>
      <article class="serv rv"><span class="serv-n">03</span><h3>Painéis decorativos</h3><p>Composições sob medida para valorizar recepções, escritórios, lojas e ambientes residenciais.</p></article>
      <article class="serv rv"><span class="serv-n">04</span><h3>Iluminação embutida</h3><p>Fitas de LED e spots posicionados para realçar o relevo e criar atmosfera de galeria.</p></article>
    </div>
  </div>
</section>

<section class="sec" id="obras">
  <div class="wrap">
    <header class="sec-h rv"><p class="eyebrow">// Trabalhos</p><h2>Instalações em andamento</h2><p class="mut">Registros reais de obras do dia a dia. Veja mais no Instagram.</p></header>
    <div class="galeria">
      <figure class="rv"><img src="img/obra-1.webp" alt="Instalação de gesso 3D Pétalas em parede com spots embutidos" loading="lazy" width="1600" height="774"><figcaption>Instalação em parede com spots embutidos</figcaption></figure>
      <figure class="rv"><img src="img/obra-2.webp" alt="Parede de gesso 3D Pétalas sendo instalada em sala" loading="lazy" width="1600" height="774"><figcaption>Parede principal em instalação</figcaption></figure>
    </div>
  </div>
</section>

<section class="sec sec-calc" id="calculadora">
  <div class="wrap calc-grid">
    <div class="rv">
      <p class="eyebrow">// Orçamento online</p>
      <h2>Calcule o valor do seu gesso 3D</h2>
      <p class="mut">Informe as medidas da parede e veja uma estimativa na hora. O valor de referência é de <b>R$ {PRECO_M2},00 por m²</b>.</p>
      <ul class="check"><li>Resultado instantâneo, sem compromisso</li><li>Envie a estimativa direto pelo WhatsApp</li><li>Valor final confirmado após avaliação do local</li></ul>
    </div>
    <form class="calc rv" id="calc" data-preco="{PRECO_M2}" data-wa="{WA}" novalidate>
      <div class="calc-modo" role="tablist" aria-label="Como informar a medida">
        <button type="button" class="on" data-modo="lxa" role="tab" aria-selected="true">Largura × Altura</button>
        <button type="button" data-modo="m2" role="tab" aria-selected="false">Já sei os m²</button>
      </div>
      <div class="calc-campos" id="campos-lxa">
        <label>Largura da parede (m)<input id="c-larg" inputmode="decimal" placeholder="Ex.: 4,5" autocomplete="off"></label>
        <label>Altura da parede (m)<input id="c-alt" inputmode="decimal" placeholder="Ex.: 2,7" autocomplete="off"></label>
      </div>
      <div class="calc-campos um" id="campos-m2" hidden>
        <label>Área total (m²)<input id="c-m2" inputmode="decimal" placeholder="Ex.: 12" autocomplete="off"></label>
      </div>
      <label>Outras paredes? Some aqui a área extra (m²) <small>(opcional)</small><input id="c-extra" inputmode="decimal" placeholder="Ex.: 6" autocomplete="off"></label>
      <label>Modelo
        <select id="c-modelo"><option>Pétalas</option><option>Mini Colina</option><option>Diamante</option><option>Ainda não sei</option></select>
      </label>
      <div class="calc-res" aria-live="polite">
        <div><span>Área</span><b id="r-area">0 m²</b></div>
        <div class="tot"><span>Valor estimado</span><b id="r-total">R$ 0,00</b></div>
      </div>
      <p class="calc-aviso" id="r-erro" role="alert" hidden></p>
      <a class="btn btn-ouro" id="r-wa" href="{WA}" target="_blank" rel="noopener">{ICON_WA} Enviar estimativa no WhatsApp</a>
      <p class="mini">Estimativa para fins informativos. Não inclui itens fora do escopo combinado, como reparos na base. O valor final é confirmado após avaliação.</p>
    </form>
  </div>
</section>

<section class="sec" id="como">
  <div class="wrap">
    <header class="sec-h rv"><p class="eyebrow">// Como funciona</p><h2>Do primeiro contato à parede pronta</h2></header>
    <ol class="passos">
      <li class="rv"><b>01</b><h3>Conversa</h3><p>Você chama no WhatsApp e conta o que imagina para o ambiente.</p></li>
      <li class="rv"><b>02</b><h3>Orçamento</h3><p>Com as medidas e fotos, enviamos o valor e o prazo combinados.</p></li>
      <li class="rv"><b>03</b><h3>Instalação</h3><p>Preparo da base, colagem das placas, rejunte e acabamento.</p></li>
      <li class="rv"><b>04</b><h3>Entrega</h3><p>Limpeza do local e conferência do resultado junto com você.</p></li>
    </ol>
  </div>
</section>

<section class="sec sec-esc" id="sobre">
  <div class="wrap-s sobre rv">
    <p class="eyebrow">// Sobre a Dourado Gesso 3D</p>
    <h2>Dedicação em cada parede</h2>
    <p>Temos um ano de experiência com gesso 3D. Começamos por acaso e tomamos gosto pela profissão. Por isso, todo trabalho é feito com muito profissionalismo e dedicação, para entregar sempre o melhor resultado.</p>
    <p>Somos de Novo Gama (GO) e atendemos em todo o Distrito Federal e Entorno. Você fala direto com quem executa o serviço, do orçamento até a entrega.</p>
    <ul class="valores"><li><b>Capricho</b><span>Alinhamento e acabamento conferidos em cada peça.</span></li><li><b>Transparência</b><span>Valor e prazo combinados antes de começar.</span></li><li><b>Compromisso</b><span>Cuidado com o seu espaço, do início ao fim.</span></li></ul>
    <a class="btn btn-ouro" href="{wa('Olá! Vim pelo site e gostaria de conversar sobre um projeto.')}" target="_blank" rel="noopener">Falar com a gente</a>
  </div>
</section>

<section class="sec" id="blog">
  <div class="wrap">
    <header class="sec-h rv"><p class="eyebrow">// Blog</p><h2>Ideias e guias sobre gesso 3D</h2><p class="mut">Conteúdo para você decidir com segurança.</p></header>
    <div class="posts">{posts}</div>
    <p class="centro"><a class="btn btn-linha" href="blog/index.html">Ver todos os artigos</a></p>
  </div>
</section>

<section class="sec sec-ig" id="instagram">
  <div class="wrap ig-box rv">
    <div class="ig-ic">{ICON_IG}</div>
    <div><p class="eyebrow">// Instagram</p><h2>@{INSTA}</h2><p class="mut">Vídeos de instalação, antes e depois e novidades. Siga e acompanhe de perto o nosso trabalho.</p></div>
    <a class="btn btn-ouro" href="{IG}" target="_blank" rel="noopener">{ICON_IG} Seguir no Instagram</a>
  </div>
</section>

<section class="sec" id="faq">
  <div class="wrap faq">
    <header class="sec-h rv"><p class="eyebrow">// Dúvidas</p><h2>Perguntas frequentes</h2></header>
    <div class="rv">{faq_html}</div>
  </div>
</section>

<section class="sec sec-esc" id="contato">
  <div class="wrap contato">
    <div class="rv">
      <p class="eyebrow">// Contato</p>
      <h2>Vamos conversar sobre a sua parede</h2>
      <p class="mut">Atendemos todo o Distrito Federal e Entorno. Preencha o formulário e abriremos uma conversa no WhatsApp, ou fale direto por um dos canais.</p>
      <ul class="canais">
        <li>{ICON_WA}<div><b>WhatsApp</b><a href="{WA}" target="_blank" rel="noopener">{WHATS_FMT}</a></div></li>
        {(f'<li>{ICON_MAIL}<div><b>E-mail</b><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>' if TEM_EMAIL else "")}
        <li>{ICON_IG}<div><b>Instagram</b><a href="{IG}" target="_blank" rel="noopener">@{INSTA}</a></div></li>
        <li>{ICON_PIN}<div><b>Região</b><span>Novo Gama, GO · todo o DF e Entorno</span></div></li>
      </ul>
    </div>
    <form class="form rv" id="form-contato" data-wa="{WA}" novalidate>
      <label>Seu nome<input id="f-nome" required autocomplete="name"></label>
      <label>Cidade / bairro<input id="f-cidade" autocomplete="address-level2" placeholder="Ex.: Novo Gama"></label>
      <label>Como podemos ajudar?<textarea id="f-msg" rows="4" placeholder="Conte o que você precisa: cômodo, medidas aproximadas, modelo de interesse..."></textarea></label>
      <label class="aceite"><input type="checkbox" id="f-ok" required> <span>Concordo com a <a href="politica-de-privacidade.html">Política de Privacidade</a>.</span></label>
      <p class="calc-aviso" id="f-erro" role="alert" hidden></p>
      <button class="btn btn-ouro" type="submit">{ICON_WA} Enviar pelo WhatsApp</button>
      <p class="mini">Ao enviar, abrimos o WhatsApp com a sua mensagem pronta. Nenhum dado é guardado neste site.</p>
    </form>
  </div>
</section>
"""
    h += rodape()
    write("index.html", h)

# ---------------------------------------------------------------- BLOG
def art_ld(a):
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["titulo"], "description": a["desc"],
          "image": f"{SITE_URL}/{a['img']}", "datePublished": a["data"], "dateModified": HOJE,
          "author": {"@type": "Organization", "name": NOME},
          "publisher": {"@type": "Organization", "name": NOME, "logo": {"@type": "ImageObject", "url": SITE_URL + "/img/logo-marca.png"}},
          "mainEntityOfPage": f"{SITE_URL}/blog/{a['slug']}.html"}
    return f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'

def blog():
    for a in ARTIGOS:
        h = head(a["titulo"] + " | " + NOME, a["desc"], root="../", path=f"blog/{a['slug']}.html",
                 extra=art_ld(a), og_img=a["img"], tipo="article")
        h += topo("../")
        outros = [x for x in ARTIGOS if x["slug"] != a["slug"]][:3]
        rel = "".join(f'<a class="rel" href="{x["slug"]}.html"><span class="tag">{e(x["cat"])}</span><b>{e(x["titulo"])}</b></a>' for x in outros)
        corpo = a["corpo"].replace("{EX1}", f"{10.8*PRECO_M2:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")).replace("{PRECO}", str(PRECO_M2)).replace("{WHATS_FMT}", WHATS_FMT)
        data_br = datetime.date.fromisoformat(a["data"]).strftime("%d/%m/%Y")
        h += f"""
<article class="artigo">
  <header class="art-h"><div class="wrap-s">
    <nav class="crumb" aria-label="Você está em"><a href="../index.html">Início</a> / <a href="index.html">Blog</a> / <span>{e(a['cat'])}</span></nav>
    <span class="tag">{e(a['cat'])}</span>
    <h1>{e(a['titulo'])}</h1>
    <p class="meta">Por Dourado Gesso 3D · <time datetime="{a['data']}">{data_br}</time> · {a['min']} min de leitura</p>
  </div></header>
  <div class="wrap-s"><img class="art-capa" src="../{a['img']}" alt="{e(a['alt'])}" width="1100" height="620"></div>
  <div class="wrap-s corpo">
{corpo}
    <aside class="art-cta"><h3>Quer gesso 3D na sua casa?</h3><p>Calcule o valor na hora ou fale direto com a gente.</p><div><a class="btn btn-ouro" href="../index.html#calculadora">Calcular orçamento</a> <a class="btn btn-linha" href="{wa('Olá! Li o artigo ' + a['titulo'] + ' e gostaria de um orçamento.')}" target="_blank" rel="noopener">WhatsApp</a></div></aside>
  </div>
  <div class="wrap rel-box"><h3>Continue lendo</h3><div class="rel-g">{rel}</div></div>
</article>
"""
        h += rodape("../")
        write(f"blog/{a['slug']}.html", h)
    h = head("Blog de Gesso 3D | Dicas, preços e ideias | " + NOME,
             "Artigos sobre gesso 3D para sala, preço por m², modelos, instalação e manutenção. Conteúdo da Dourado Gesso 3D, Brasília e Entorno.",
             root="../", path="blog/index.html")
    h += topo("../")
    cards = "".join(f"""<a class="post-card" href="{a['slug']}.html"><div class="post-img"><img src="../{a['img']}" alt="{e(a['alt'])}" loading="lazy" width="600" height="400"></div><div class="post-tx"><span class="tag">{e(a['cat'])}</span><h2>{e(a['titulo'])}</h2><p>{e(a['resumo'])}</p><span class="mais">Ler artigo →</span></div></a>""" for a in ARTIGOS)
    h += f"""<section class="sec pg-topo"><div class="wrap"><header class="sec-h"><p class="eyebrow">// Blog</p><h1>Tudo sobre gesso 3D</h1><p class="mut">Guias práticos para decorar com sofisticação e decidir com segurança.</p></header><div class="posts">{cards}</div></div></section>"""
    h += rodape("../")
    write("blog/index.html", h)

# ---------------------------------------------------------------- LEGAL
def legal(slug, titulo, desc, corpo):
    h = head(f"{titulo} | {NOME}", desc, path=f"{slug}.html")
    h += topo()
    h += f'<section class="sec pg-topo"><div class="wrap-s corpo legal"><h1>{titulo}</h1><p class="meta">Última atualização: {datetime.date.fromisoformat(HOJE).strftime("%d/%m/%Y")}</p>{corpo}</div></section>'
    h += rodape()
    write(f"{slug}.html", h)

def legais():
    CT = (f'<a href="mailto:{EMAIL}">{EMAIL}</a> ou WhatsApp {WHATS_FMT}' if TEM_EMAIL else f'WhatsApp {WHATS_FMT}')
    legal("politica-de-privacidade", "Política de Privacidade",
          "Como a Dourado Gesso 3D trata dados pessoais, em conformidade com a LGPD (Lei 13.709/2018).", f"""
<p>A <b>{NOME}</b> ("nós") respeita a sua privacidade. Esta política explica quais dados podem ser tratados quando você usa este site e como exercer seus direitos, conforme a Lei Geral de Proteção de Dados (Lei nº 13.709/2018, LGPD).</p>
<h2>1. Quem é o controlador</h2>
<p>Controlador: {NOME}, Novo Gama (GO). Contato para assuntos de privacidade: {CT}.</p>
<h2>2. Dados que tratamos</h2>
<ul><li><b>Dados que você informa:</b> nome, cidade/bairro e a mensagem digitada no formulário de contato ou na calculadora. Esses dados são usados apenas para montar uma mensagem de WhatsApp que <u>você</u> decide enviar. Este site não grava essas informações em servidor próprio.</li>
<li><b>Dados de navegação:</b> ao acessar o site, o provedor de hospedagem pode registrar dados técnicos, como endereço IP, navegador e data/hora de acesso, para segurança e funcionamento.</li>
<li><b>Preferências:</b> guardamos no seu navegador (armazenamento local) apenas a informação de que você leu o aviso de cookies.</li></ul>
<h2>3. Finalidades e bases legais</h2>
<ul><li>Responder a pedidos de orçamento e contato: procedimentos preliminares a contrato e legítimo interesse (art. 7º, V e IX, LGPD).</li>
<li>Segurança e funcionamento do site: legítimo interesse.</li>
<li>Comunicação pelo WhatsApp: ao enviar a mensagem, você a envia por iniciativa própria, e o tratamento passa a seguir também os termos do WhatsApp.</li></ul>
<h2>4. Compartilhamento</h2>
<p>Não vendemos dados pessoais. Podemos compartilhar informações com prestadores essenciais ao funcionamento do site (hospedagem, fonte tipográfica do Google Fonts) e com o WhatsApp/Meta e o Instagram, quando você escolhe clicar nesses canais. Cada um tem política de privacidade própria.</p>
<h2>5. Serviços de terceiros</h2>
<ul><li><b>Google Fonts:</b> as fontes são carregadas dos servidores do Google, que pode receber seu endereço IP.</li>
<li><b>WhatsApp e Instagram:</b> links externos; ao clicar, você passa a navegar nesses serviços.</li></ul>
<h2>6. Armazenamento e segurança</h2>
<p>Mantemos os dados de contato recebidos por WhatsApp ou e-mail pelo tempo necessário para atender o seu pedido e cumprir obrigações legais. Adotamos medidas razoáveis de segurança, mas nenhum sistema é totalmente imune a riscos.</p>
<h2>7. Seus direitos</h2>
<p>Você pode solicitar confirmação de tratamento, acesso, correção, anonimização, portabilidade, eliminação, informação sobre compartilhamento e revogação de consentimento (art. 18, LGPD), escrevendo para {CT}. Também pode reclamar à Autoridade Nacional de Proteção de Dados (ANPD).</p>
<h2>8. Crianças e adolescentes</h2>
<p>Este site é voltado a maiores de 18 anos e não coleta dados de menores de forma intencional.</p>
<h2>9. Alterações</h2>
<p>Podemos atualizar esta política. A data da última atualização fica no topo da página.</p>
""")
    legal("termos-de-uso", "Termos de Uso",
          "Termos de uso do site da Dourado Gesso 3D: informações, orçamentos estimados e limites de responsabilidade.", f"""
<p>Ao acessar este site, você concorda com os termos abaixo. Se não concordar, pedimos que não o utilize.</p>
<h2>1. Sobre o site</h2>
<p>O site da <b>{NOME}</b> apresenta serviços de instalação de gesso 3D, ripados e painéis decorativos, além de conteúdos informativos no blog. Atendemos Brasília, o Distrito Federal e o Entorno.</p>
<h2>2. Calculadora e orçamentos</h2>
<p>A calculadora gera uma <b>estimativa</b> com base no valor de referência de R$ {PRECO_M2},00 por m² e nas medidas informadas por você. Ela não constitui proposta firme nem contrato. O valor final depende de avaliação do local (condição da base, acesso, complexidade, modelo e acabamento) e é confirmado antes do início do serviço. Valores podem ser alterados sem aviso prévio.</p>
<h2>3. Conteúdo informativo</h2>
<p>Os artigos do blog têm caráter educativo e não substituem avaliação técnica no local. Imagens são ilustrativas; o resultado real pode variar conforme iluminação, cor e dimensões do ambiente.</p>
<h2>4. Propriedade intelectual</h2>
<p>Textos, logotipo, fotos e demais materiais pertencem à {NOME} ou são usados com autorização. É proibida a reprodução sem permissão por escrito.</p>
<h2>5. Uso adequado</h2>
<p>Você se compromete a usar o site de forma lícita, sem tentar comprometer sua segurança ou disponibilidade, e a fornecer informações verdadeiras nos contatos.</p>
<h2>6. Links externos</h2>
<p>O site contém links para WhatsApp, Instagram e outros serviços. Não somos responsáveis pelo conteúdo ou pelas políticas desses terceiros.</p>
<h2>7. Limitação de responsabilidade</h2>
<p>Empenhamo-nos para manter as informações corretas, mas não garantimos que o site esteja sempre livre de erros ou indisponibilidades. A contratação do serviço é regida pela proposta firmada entre as partes e pelo Código de Defesa do Consumidor.</p>
<h2>8. Lei aplicável e foro</h2>
<p>Estes termos seguem a legislação brasileira. Fica eleito o foro do domicílio do consumidor para dirimir dúvidas, conforme o CDC.</p>
<h2>9. Contato</h2>
<p>Dúvidas: {CT}.</p>
""")
    legal("politica-de-cookies", "Política de Cookies",
          "Quais cookies e armazenamentos o site da Dourado Gesso 3D utiliza.", f"""
<p>Cookies são pequenos arquivos que os sites guardam no seu navegador. Esta página explica como o site da <b>{NOME}</b> lida com eles.</p>
<h2>1. O que usamos</h2>
<ul><li><b>Armazenamento essencial (localStorage):</b> guarda apenas a sua escolha no aviso de cookies, para não exibi-lo novamente. Não identifica você.</li></ul>
<h2>2. O que não usamos</h2>
<p>No momento, este site <b>não utiliza</b> cookies de publicidade, de rastreamento ou de análise de audiência. Se passarmos a usar ferramentas como Google Analytics ou pixels de anúncios, atualizaremos esta política e pediremos o seu consentimento antes.</p>
<h2>3. Cookies de terceiros</h2>
<p>As fontes do Google Fonts e os links para Instagram e WhatsApp podem, ao serem acessados, definir seus próprios cookies conforme as políticas dessas empresas.</p>
<h2>4. Como gerenciar</h2>
<p>Você pode apagar ou bloquear cookies e dados de sites nas configurações do seu navegador. Bloquear o armazenamento essencial não impede o uso do site.</p>
<h2>5. Contato</h2>
<p>Dúvidas: {CT}.</p>
""")

def extras():
    h = head("Página não encontrada | " + NOME, "Página não encontrada.", path="404.html").replace('content="index, follow, max-image-preview:large"', 'content="noindex"')
    h += topo() + '<section class="sec pg-topo"><div class="wrap-s centro"><p class="eyebrow">Erro 404</p><h1>Página não encontrada</h1><p class="mut">O endereço que você tentou abrir não existe mais.</p><p><a class="btn btn-ouro" href="index.html">Voltar ao início</a></p></div></section>' + rodape()
    write("404.html", h)
    urls = ["", "blog/index.html", "politica-de-privacidade.html", "termos-de-uso.html", "politica-de-cookies.html"] + [f"blog/{a['slug']}.html" for a in ARTIGOS]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE_URL}/{u}</loc><lastmod>{HOJE}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")

if __name__ == "__main__":
    home(); blog(); legais(); extras()
    print("ok:", len(ARTIGOS), "artigos | e-mail:", "definido" if os.environ.get("DOURADO_EMAIL") else "PENDENTE (defina DOURADO_EMAIL)")
