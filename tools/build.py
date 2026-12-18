# Builds the page in every language of LANGS from the texts in <name>.py and one template.
# Edit the texts, then run: python3 tools/build.py   (the App Store link is APP below).
import html, json, sys, importlib.util
from pathlib import Path
SITE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent; APP = "https://apps.apple.com/app/id6842459028"; URL = "https://moyo.updt.cc/"
e = html.escape
LANGS = [("en", "en", "", "English"), ("ru", "ru", "ru/", "Русский"), ("ja", "ja", "ja/", "日本語"),
         ("ko", "ko", "ko/", "한국어"), ("zh-hant", "zh-Hant", "zh-hant/", "繁體中文"),
         ("zh-hans", "zh-Hans", "zh-hans/", "简体中文"), ("sl", "sl", "sl/", "Slovenščina")]  # text file, hreflang, folder, name
def load(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + ".py")); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.L
def tseg(L): return (f'<div class="tseg" role="group" aria-label="{L["theme"]}">' + "".join(
    f'<button class="tseg-b" role="radio" data-theme-v="{v}" aria-label="{L[v]}"><i data-lucide="{i}"></i></button>' for v, i in (("light","sun"),("dark","moon"),("system","monitor"))) + '</div>')
def page(L):
    b = L["base"]; m = L.get("media", L["lang"].lower()); fs = "" if L["lang"] == "en" or not m else "-" + m; live = "live" + ("" if L["lang"] == "en" else "-" + L["lang"].lower()); url = URL + next(d for _, h, d, _ in LANGS if h == L["lang"])
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": URL + "#org", "name": "UPDT d. o. o.", "url": "https://updt.cc/", "email": "moyo@updt.cc", "logo": URL + "img/icon-240.png"},
        {"@type": "WebSite", "@id": URL + "#site", "url": URL, "name": "Moyo", "inLanguage": [h for _, h, _, _ in LANGS], "publisher": {"@id": URL + "#org"}},
        {"@type": "MobileApplication", "@id": URL + "#app", "name": "Moyo", "alternateName": ["Moyo Go", "Moyo – Go Game (Baduk/Weiqi)"], "url": url,
         "description": L["app_desc"], "inLanguage": L["lang"], "operatingSystem": "iOS 17 or later, iPadOS, watchOS", "applicationCategory": "GameApplication",
         "applicationSubCategory": "Board game", "genre": ["Board", "Strategy", "Education"], "image": URL + "img/icon-240.png",
         "screenshot": [URL + "media/s-report.webp", URL + "media/s-library.webp", URL + "media/s-learn.webp", URL + "media/book.webp"],
         "featureList": L["features"],
         "offers": [{"@type": "Offer", "name": "Free", "price": L.get("price_free", "0"), "priceCurrency": L.get("price_currency", "USD")},
                    {"@type": "Offer", "name": "Moyo Pro", "price": L.get("price_pro", "0.99"), "priceCurrency": L.get("price_currency", "USD"), "description": L["offer_pro"], "priceValidUntil": "2027-01-07"}],
         "publisher": {"@id": URL + "#org"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in L["faq"]]},
        {"@type": "VideoObject", "name": L["video_name"], "description": L["video_desc"], "thumbnailUrl": URL + f"media/moyo-promo{fs}.webp",
         "contentUrl": URL + f"media/moyo-promo{fs}.mp4", "uploadDate": "2026-12-12", "duration": "PT41S", "publisher": {"@id": URL + "#org"}},
        {"@type": "VideoObject", "name": L["rec_title"], "description": L["rec_alt"], "thumbnailUrl": URL + f"media/{live}.webp",
         "contentUrl": URL + f"media/{live}.mp4", "uploadDate": "2026-12-17", "duration": "PT34S", "publisher": {"@id": URL + "#org"}}]}
    css = "".join(f'<link rel="stylesheet" href="{b}{c}">\n' for c in ["tokens/colors.css","tokens/accents.css","tokens/palettes.css","tokens/motion.css","tokens/type.css","tokens/space.css","tokens/scrollbar.css","tokens/icons.css","tokens/components.css","tokens/layers.css","tokens/data.css","tokens/nav.css","tokens/soft.css","moyo.css","site.css","apple.css"])
    js = "".join(f'<script src="{b}{s}" defer></script>\n' for s in ["js/scroll-lock.js","js/layers.js","js/data.js","js/nav.js","js/scrollbar.js","site.js","apple.js"])
    nav = "".join(f'<a class="nav-link" href="{h}">{e(t)}</a>' for h, t in L["nav"])
    facts = "".join(f'<li><i data-lucide="{i}"></i><span><b>{e(t)}</b>{e(s)}</span></li>' for i, t, s in L["facts"])
    def why(items): return "".join(f'<li><i data-lucide="{i}"></i><h3>{e(t)}</h3><p>{e(p)}</p></li>' for i, t, p in items)
    rules = "".join(f'<li><img src="{b}media/rule-{k + 1}.webp" alt="{e(t)}" width="720" height="720" loading="lazy"><div class="rules-tx"><span class="rules-n">{k + 1}</span><h3>{e(t)}</h3></div><p>{e(p)}</p></li>' for k, (t, p) in enumerate(L["rules"]))
    learn = "".join(f'<li><h3>{e(t)}</h3><p>{e(p)}</p></li>' for t, p in L["learn"])
    paths = "".join(f'<a class="path" href="{h}"><i data-lucide="{i}"></i><span><b>{e(t)}</b>{e(p)}</span><i class="path-go" data-lucide="chevron-right"></i></a>' for h, i, t, p in L["paths"])
    rec = "".join(f'<li><h3>{e(t)}</h3><p>{e(p)}</p></li>' for t, p in L["rec"])
    chs = "".join(f'''
        <article class="ch" data-ch="{k}">
          <p class="ch-kicker">{e(kk)}</p>
          <h2 class="ch-title">{e(t)}</h2>
          <p class="ch-text">{e(p)}</p>
          <div class="iphone ch-phone" aria-hidden="true"><video data-src="{b}media/{m}.mp4" poster="{b}media/{m}.webp" muted loop playsinline preload="none"></video></div>
        </article>''' for k, (kk, t, p, m) in enumerate(L["ch"]))
    chv = "".join(f'\n          <video data-src="{b}media/{m}.mp4" poster="{b}media/{m}.webp" muted loop playsinline preload="none"{" class=\"on\"" if k == 0 else ""}></video>' for k, (_, _, _, m) in enumerate(L["ch"]))
    bo = L["bento"]
    plan = lambda name, price, per, note, items, pro: (f'<article class="plan{" plan-pro" if pro else ""}"><div class="plan-head"><h3 class="plan-name">{e(name)}</h3>'
        f'<p class="plan-price">{e(price)}{f"<span>{e(per)}</span>" if per else ""}</p><p class="plan-note">{e(note)}</p></div><ul class="plan-list">'
        + "".join(f'<li><i data-lucide="check"></i>{e(x)}</li>' for x in items) + '</ul></article>')
    fr, pr = L["free"], L["pro"]
    faq = "".join(f'\n        <details class="acc-item"><summary><span>{e(q)}</span></summary><div class="acc-body"><p>{e(a)}</p></div></details>' for q, a in L["faq"])
    story = "".join(f"<p>{e(p)}</p>" for p in L["story"])
    alt = lambda lang, href: f'<link rel="alternate" hreflang="{lang}" href="{href}">'
    return f'''<!doctype html>
<html lang="{L["lang"]}" data-store="moyo" data-theme-default="light" data-accent-default="moyo" data-auth="guest">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="apple-itunes-app" content="app-id=6842459028">
<meta name="theme-color" content="#fbf7f0" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0a0a0b" media="(prefers-color-scheme: dark)">
<link rel="icon" type="image/png" sizes="32x32" href="{b}img/favicon-32.png">
<link rel="apple-touch-icon" href="{b}img/apple-touch-icon.png">
<link rel="canonical" href="{url}">
{"".join(alt(h, URL + d) + chr(10) for _, h, d, _ in LANGS)}{alt("x-default", URL)}
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(L["og_title"])}">
<meta property="og:description" content="{e(L["desc"])}">
<meta property="og:image" content="{URL}img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:site_name" content="Moyo">
<meta property="og:image:alt" content="Moyo, the Go app">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(L["og_title"])}">
<meta name="twitter:description" content="{e(L["desc"])}">
<meta name="twitter:image" content="{URL}img/og.png">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="keywords" content="{e(L["keywords"])}">
<title>{e(L["title"])}</title>
<meta name="description" content="{e(L["desc"])}">
<link rel="preload" href="{b}fonts/GeneralSans-500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{b}fonts/GeneralSans-400.woff2" as="font" type="font/woff2" crossorigin>
{css}<link rel="preload" as="image" href="{b}media/board.jpg">
<script src="{b}js/lang.js"></script>
<script src="{b}js/stats.js" defer></script>
<script src="{b}js/theme.js"></script>
<script>document.documentElement.classList.add('js')</script>
<script src="https://unpkg.com/lucide@0.460.0/dist/umd/lucide.min.js"></script>
{js}<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>

<header class="site-header">
  <div class="wrap">
    <a class="logo" href="#top" aria-label="{e(L["home"])}"><img src="{b}img/icon-96.png" alt="" width="28" height="28">Moyo</a>
    <nav class="navmenu" aria-label="{e(L["main_nav"])}">{nav}</nav>
    <div class="nav-end"><div class="nav-guest"><a class="btn btn-accent btn-sm" href="{APP}">{e(L["cta"])}</a></div></div>
    <button class="burger" id="burger" aria-label="{e(L["menu"])}" aria-expanded="false" aria-controls="mnav"><span></span><span></span></button>
  </div>
</header>
<div class="mnav" id="mnav" data-modal-layer role="dialog" aria-modal="true" aria-label="{e(L["navigation"])}"><div class="mnav-in">
  <nav class="mnav-list" id="mnav-list"></nav>
  <div class="mnav-actions">
    <div class="m-guest"><a class="btn btn-accent" href="{APP}">{e(L["cta"])}</a></div>
    <div class="mtheme"><span>{e(L["theme"])}</span>{tseg(L)}</div>
  </div>
</div></div>

<main id="top">
  <section class="ahero">
    <div class="wrap">
      <a class="ahero-new" href="#review"><b>{e(L["new11"][0])}</b><span>{e(L["new11"][1])}</span><i data-lucide="chevron-right"></i></a>
      <h1 class="ahero-title">{e(L["hero_title"])}</h1>
      <p class="ahero-lead">{e(L["hero_lead"])}</p>
      <div class="ahero-cta">
        <a class="btn btn-accent btn-lg" href="{APP}">{e(L["cta"])}</a>
        <a class="alink" href="#film">{e(L["hero_watch"])}<i data-lucide="chevron-right"></i></a>
      </div>
      <div class="ahero-stage">
        <div class="stage-photo">
          <video class="stage-video" src="{b}media/board.mp4" poster="{b}media/board.jpg" muted loop playsinline preload="metadata" aria-label="{e(L["hero_alt"])}"></video>
        </div>
        <div class="iphone stage-phone" aria-hidden="true">
          <video src="{b}media/replay-sync.mp4" poster="{b}media/replay.webp" muted loop playsinline preload="metadata"></video>
        </div>
      </div>
    </div>
  </section>

  <section class="afacts" aria-label="{e(L["at_glance"])}">
    <div class="wrap"><ul class="facts">{facts}</ul></div>
  </section>

  <section class="apaths" aria-label="{e(L["at_glance"])}">
    <div class="wrap"><div class="paths">{paths}</div></div>
  </section>

  <section class="asetup" id="learn">
    <div class="wrap">
      <div class="a-head"><p class="a-kicker">{e(L["learn_kicker"])}</p><h2 class="a-title">{e(L["learn_title"])}</h2><p class="a-lead">{e(L["learn_lead"])}</p></div>
      <div class="setup setup-learn">
        <figure class="setup-fig"><img class="ipad-shot" src="{b}media/ipad-together.webp" alt="{e(L["learn_alt"])}" width="820" height="1180" loading="lazy"></figure>
        <ul class="setup-list">{learn}</ul>
      </div>
    </div>
  </section>

  <section class="arules" id="rules" aria-labelledby="rules-h">
    <div class="wrap">
      <div class="a-head"><p class="a-kicker">{e(L["rules_kicker"])}</p><h2 class="a-title" id="rules-h">{e(L["rules_title"])}</h2><p class="a-lead">{e(L["rules_lead"])}</p></div>
      <ol class="rules">{rules}</ol>
      <p class="rules-more">{e(L["rules_more"])} <b>{e(L["rules_cta"])}</b></p>
    </div>
  </section>

  <section class="awhy" id="live">
    <div class="wrap">
      <div class="a-head"><p class="a-kicker">{e(L["live_kicker"])}</p><h2 class="a-title">{e(L["live_title"])}</h2></div>
      <ul class="why">{why(L["live"])}</ul>
    </div>
  </section>

  <section class="asetup" id="record">
    <div class="wrap">
      <div class="a-head"><p class="a-kicker">{e(L["rec_kicker"])}</p><h2 class="a-title">{e(L["rec_title"])}</h2><p class="a-lead">{e(L["rec_lead"])}</p></div>
      <div class="setup setup-live">
        <figure class="setup-fig">
          <div class="live"><video class="live-video" data-src="{b}media/{live}.mp4" poster="{b}media/{live}.webp" muted loop playsinline preload="none" width="720" height="1280" aria-label="{e(L["rec_alt"])}"></video></div>
          <figcaption class="setup-cap">{e(L["rec_cap"])}</figcaption>
        </figure>
        <ul class="setup-list">{rec}</ul>
      </div>
    </div>
  </section>

  <section class="awhy aeff" id="battery" aria-labelledby="eff-h">
    <div class="wrap">
      <div class="a-head"><p class="a-kicker">{e(L["eff_kicker"])}</p><h2 class="a-title" id="eff-h">{e(L["eff_title"])}</h2><p class="a-lead">{e(L["eff_lead"])}</p></div>
      <ul class="why">{why(L["eff"])}</ul>
    </div>
  </section>

  <section class="chapters" id="review">
    <div class="wrap ch-grid">
      <div class="ch-list">{chs}
      </div>
      <div class="ch-stick" aria-hidden="true">
        <div class="iphone ch-main">{chv}
        </div>
      </div>
    </div>
  </section>

  <section class="afilm" id="film">
    <div class="wrap">
      <div class="a-head"><p class="a-kicker">{e(L["film_kicker"])}</p><h2 class="a-title">{e(L["film_title"])}</h2></div>
      <div class="film"><video src="{b}media/moyo-promo{fs}.mp4" poster="{b}media/moyo-promo{fs}.webp" controls playsinline preload="none" aria-label="{e(L["film_alt"])}"></video></div>
      <p class="film-links">{e(L["film_vertical"])} <a href="{b}media/moyo-promo-vertical{fs}.mp4">{e(L["film_watch"])}</a></p>
    </div>
  </section>

  <section class="afeat" id="features">
    <div class="wrap">
      <div class="a-head"><p class="a-kicker">{e(L["more_kicker"])}</p><h2 class="a-title">{e(L["more_title"])}</h2></div>
      <div class="bento">
        <article class="bc bc-report">
          <div class="bc-tx"><h3 class="bc-title">{e(bo["report"][0])}</h3><p class="bc-text">{e(bo["report"][1])}</p></div>
          <div class="iphone bc-phone"><img src="{b}media/s-report.webp" alt="{e(bo["report"][2])}" width="600" height="1304" loading="lazy"></div>
        </article>
        <article class="bc bc-lang">
          <p class="bc-big">50</p>
          <div class="bc-tx"><h3 class="bc-title">{e(bo["lang"][0])}</h3><p class="bc-text">{e(bo["lang"][1])}</p></div>
        </article>
        <article class="bc bc-import">
          <div class="bc-tx"><h3 class="bc-title">{e(bo["imp"][0])}</h3><p class="bc-text">{e(bo["imp"][1])}</p></div>
          <p class="bc-words">{" ".join(f'<span{" class=\"hl\"" if w == "SGF" else ""}>{e(w)}</span>' for w in bo["imp"][2])}</p>
        </article>
        <article class="bc bc-library">
          <div class="bc-tx"><h3 class="bc-title">{e(bo["lib"][0])}</h3><p class="bc-text">{e(bo["lib"][1])}</p></div>
          <div class="iphone bc-phone"><img src="{b}media/s-library.webp" alt="{e(bo["lib"][2])}" width="600" height="1304" loading="lazy"></div>
        </article>
        <article class="bc bc-learn">
          <div class="bc-tx"><h3 class="bc-title">{e(bo["learn"][0])}</h3><p class="bc-text">{e(bo["learn"][1])}</p></div>
          <div class="iphone bc-phone"><img src="{b}media/s-learn.webp" alt="{e(bo["learn"][2])}" width="600" height="1304" loading="lazy"></div>
        </article>
      </div>
    </div>
  </section>

  <section class="awhy" id="care" aria-labelledby="care-h">
    <div class="wrap">
      <div class="a-head"><p class="a-kicker">{e(L["care_kicker"])}</p><h2 class="a-title" id="care-h">{e(L["care_title"])}</h2></div>
      <ul class="why">{why(L["care"])}</ul>
    </div>
  </section>

  <section class="astory" id="story" aria-labelledby="story-h">
    <div class="wrap"><div class="fstory">
      <p class="a-kicker">{e(L["story_kicker"])}</p>
      <h2 class="a-title" id="story-h">{e(L["story_title"])}</h2>
      <div class="fstory-tx">{story}<p class="fstory-sign">{e(L["story_sign"])}</p></div>
    </div></div>
  </section>

  <section class="aprivacy" aria-labelledby="priv-h">
    <div class="wrap"><div class="priv">
      <div><p class="a-kicker">{e(L["priv_kicker"])}</p><h2 class="a-title" id="priv-h">{e(L["priv_title"])}</h2></div>
      <ul class="priv-list">{"".join(f'<li><i data-lucide="{i}"></i><span><b>{e(t)}</b>{e(s)}</span></li>' for i, t, s in L["priv"])}</ul>
    </div></div>
  </section>

  <section class="aprice" id="pricing" aria-labelledby="price-h">
    <div class="wrap">
      <div class="a-head"><p class="a-kicker">{e(L["price_kicker"])}</p><h2 class="a-title" id="price-h">{e(L["price_title"])}</h2></div>
      <div class="plans">
        {plan(fr[0], fr[1], "", fr[2], fr[3], False)}
        {plan(pr[0], pr[1], pr[2], pr[3], pr[4], True)}
      </div>
      <div class="aprice-cta"><a class="btn btn-accent btn-lg" href="{APP}">{e(L["cta"])}</a></div>
    </div>
  </section>

  <section id="faq" aria-labelledby="faq-h">
    <div class="wrap faq">
      <div class="sec-head"><h2 class="a-title" id="faq-h">{e(L["faq_title"])}</h2></div>
      <div class="acc" data-single>{faq}
      </div>
    </div>
  </section>

  <section class="afinal" aria-labelledby="final-h">
    <div class="wrap">
      <img class="afinal-icon" src="{b}img/icon-240.png" alt="" width="120" height="120" loading="lazy">
      <h2 class="afinal-title" id="final-h">{e(L["final_title"])}</h2>
      <p class="afinal-tx">{e(L["final_tx"])}</p>
      <div class="afinal-cta"><a class="store-btn" href="{APP}"><span class="store-btn-s">{e(L["store_s"])}</span><span class="store-btn-l">{e(L["store_l"])}</span></a></div>
    </div>
  </section>
</main>

<footer class="foot">
  <div class="wrap">
    <div class="foot-top">
      <div class="foot-brand"><a class="logo" href="#top"><img src="{b}img/icon-96.png" alt="" width="28" height="28">Moyo</a><p>{e(L["foot_tag"])}</p></div>
      <nav class="foot-cols" aria-label="{e(L["footer_nav"])}">
        <div><b>{e(L["foot_product"])}</b>{"".join(f'<a href="{h}">{e(t)}</a>' for h, t in L["nav"])}</div><div><b>{e(L["foot_help"])}</b><a href="{b}support/">{e(L["foot_support"])}</a></div><div><b>{e(L["foot_legal"])}</b><a href="{b}privacy/">{e(L["foot_privacy"])}</a></div>
      </nav>
    </div>
    <div class="foot-bottom"><div class="foot-meta"><span>© 2026 Moyo</span><span class="foot-langs">{" ".join(f'<a class="foot-lang" href="{b}{d}" hreflang="{h}" lang="{h}"' + (' aria-current="page"' if h == L["lang"] else '') + f'>{n}</a>' for _, h, d, n in LANGS)}</span></div>{tseg(L)}</div>
  </div>
</footer>
</body>
</html>
'''
for name, _, folder, _ in LANGS:
    if Path(__file__).with_name(name + ".py").exists():
        out = SITE / folder / "index.html"; out.parent.mkdir(exist_ok=True)
        out.write_text(page(load(name))); print("wrote", folder + "index.html")
