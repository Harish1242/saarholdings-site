#!/usr/bin/env python3
"""Generates the static SAAR Holdings site into ../repo. Run: python3 build.py"""
import os, json
OUT = os.path.join(os.path.dirname(__file__), '..')
SITE = 'https://saarholdings.co.uk'
LINKEDIN = 'https://www.linkedin.com/company/saar-holdings-uk-ltd/'
X_URL = 'https://x.com/SAARHoldings'

I = {  # Lucide-style icon paths (ISC licence)
 'chev':'<path d="m6 9 6 6 6-6"/>',
 'arrow':'<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
 'store':'<path d="M3 9 4.5 4h15L21 9"/><path d="M3 9h18v2a3 3 0 0 1-6 0 3 3 0 0 1-6 0 3 3 0 0 1-6 0Z"/><path d="M5 13v7h14v-7"/><path d="M10 20v-5h4v5"/>',
 'heart':'<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7Z"/><path d="M3.2 12h4.3l1.5-3 3 6 1.5-3h4.3"/>',
 'home':'<path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1Z"/>',
 'truck':'<path d="M14 17V6H3v11h2"/><path d="M14 9h4l3 4v4h-2"/><circle cx="7.5" cy="17.5" r="2"/><circle cx="16.5" cy="17.5" r="2"/><path d="M9.5 17.5h5"/>',
 'brief':'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><path d="M3 13h18"/>',
 'factory':'<path d="M2 20V9l6 4V9l6 4V5h4l2 15Z"/><path d="M2 20h20"/><path d="M7 17h2M13 17h2"/>',
 'bus':'<rect x="4" y="3" width="16" height="15" rx="3"/><path d="M4 11h16"/><path d="M8 18v3M16 18v3"/><circle cx="8" cy="14.5" r=".8"/><circle cx="16" cy="14.5" r=".8"/>',
 'ship':'<path d="M2 20c2 1 4 1 6 0s4-1 6 0 4 1 6 0"/><path d="M4 17 3 12h18l-2 5"/><path d="M6 12V7h12v5"/><path d="M12 4v3"/>',
 'bag':'<path d="M6 7h12l1 14H5Z"/><path d="M9 10V6a3 3 0 0 1 6 0v4"/>',
 'cart':'<circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/><path d="M2 3h3l2.7 12.3a2 2 0 0 0 2 1.7h7.6a2 2 0 0 0 2-1.6L21 8H6"/>',
 'search':'<circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/>',
 'building':'<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4"/><path d="M8 6h.01M12 6h.01M16 6h.01M8 10h.01M12 10h.01M16 10h.01M8 14h.01M12 14h.01M16 14h.01"/>',
 'rocket':'<path d="M4.5 16.5c-1.5 1.3-2 5-2 5s3.7-.5 5-2c.7-.8.7-2.1-.1-2.9a2.2 2.2 0 0 0-2.9-.1Z"/><path d="m12 15-3-3a22 22 0 0 1 2-4A12.9 12.9 0 0 1 22 2c0 2.7-.8 7.5-6 11a22.4 22.4 0 0 1-4 2Z"/><path d="M9 12H4s.6-3 2-4c1.6-1.1 5 0 5 0M12 15v5s3-.6 4-2c1.1-1.6 0-5 0-5"/>',
 'users':'<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
 'handshake':'<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.9-3.9a3 3 0 0 0-4.2 0l-.9.9a1 1 0 1 1-3-3l2.8-2.8a5.8 5.8 0 0 1 7.1-.9l.5.3a4 4 0 0 0 2.8.5L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/>',
 'globe':'<circle cx="12" cy="12" r="10"/><path d="M2 12h20"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10Z"/>',
 'chart':'<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 6-7"/>',
 'layers':'<path d="m12 2 10 5-10 5L2 7Z"/><path d="m2 17 10 5 10-5"/><path d="m2 12 10 5 10-5"/>',
 'cpu':'<rect x="5" y="5" width="14" height="14" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3"/>',
 'scale':'<path d="M12 3v18"/><path d="M5 21h14"/><path d="M3 7h18"/><path d="m6 7-3 7a3 3 0 0 0 6 0Z"/><path d="m18 7-3 7a3 3 0 0 0 6 0Z"/>',
 'calc':'<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 6h8"/><path d="M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01M8 19h.01M12 19h.01M16 19h.01"/>',
 'bank':'<path d="m3 9 9-6 9 6"/><path d="M5 10v8M9.5 10v8M14.5 10v8M19 10v8"/><path d="M3 21h18"/>',
 'stetho':'<path d="M5 3v6a5 5 0 0 0 10 0V3"/><path d="M10 14v2a5 5 0 0 0 10 0v-2"/><circle cx="20" cy="12" r="2"/>',
 'wrench':'<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9Z"/>',
 'compass':'<circle cx="12" cy="12" r="10"/><path d="m16.2 7.8-2.1 6.3-6.3 2.1 2.1-6.3Z"/>',
 'file':'<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z"/><path d="M14 2v6h6"/><path d="M9 13h6M9 17h6"/>',
 'clock':'<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 'pie':'<path d="M21.2 15.9A10 10 0 1 1 8 2.8"/><path d="M22 12A10 10 0 0 0 12 2v10Z"/>',
 'shield':'<path d="M20 13c0 5-3.5 7.5-7.7 9a1 1 0 0 1-.7 0C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.2-2.7a1.2 1.2 0 0 1 1.6 0C14.5 3.8 17 5 19 5a1 1 0 0 1 1 1Z"/><path d="m9 12 2 2 4-4"/>',
 'key':'<circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6"/><path d="m15.5 7.5 3 3L22 7l-3-3"/>',
 'check':'<path d="M20 6 9 17l-5-5"/>',
 'mail':'<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
 'phone':'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2Z"/>',
 'pin':'<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
 'flame':'<path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.4-.5-2-1-3-1.1-2.1-.2-4 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.2.4-2.3 1-3.3.3 1.5 1.5 2.8 2.5 2.8Z"/>',
 'bowl':'<path d="M2 12h20"/><path d="M20 12a8 8 0 0 1-16 0"/><path d="M8 8c0-2 2-2 2-4M12 8c0-2 2-2 2-4"/>',
 'moon':'<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
 'coffee':'<path d="M17 8h1a4 4 0 1 1 0 8h-1"/><path d="M3 8h14v9a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4Z"/><path d="M6 2v2M10 2v2M14 2v2"/>',
 'tag':'<path d="M12.6 2.6A2 2 0 0 0 11.2 2H4a2 2 0 0 0-2 2v7.2a2 2 0 0 0 .6 1.4l8.7 8.7a2.4 2.4 0 0 0 3.4 0l6.6-6.6a2.4 2.4 0 0 0 0-3.4Z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
 'box':'<path d="M21 8 12 3 3 8v8l9 5 9-5Z"/><path d="m3 8 9 5 9-5"/><path d="M12 13v8"/>',
 'target':'<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
 'trend':'<path d="m22 7-8.5 8.5-5-5L2 17"/><path d="M16 7h6v6"/>',
 'eye':'<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/>',
 'link':'<path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/>',
 'swap':'<path d="M7 16V4M3 8l4-4 4 4"/><path d="M17 8v12M21 16l-4 4-4-4"/>',
 'x':'<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
 'flag':'<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1Z"/><path d="M4 22v-7"/>',
}
def ic(n, cls='ic'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'
LI_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.45 20.45h-3.55v-5.57c0-1.33-.03-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46ZM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12ZM7.12 20.45H3.56V9h3.56Z"/></svg>'
X_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231 5.45-6.231Zm-1.161 17.52h1.833L7.084 4.126H5.117L17.083 19.77Z"/></svg>'


LOGIN = [
  ('https://os.saarholdings.co.uk/login','SAAR OS','Group operating system'),
  ('https://store.saarholdings.co.uk/login','SAAR Convenience','Store operations'),
  ('https://commerce.saarholdings.co.uk/login','DENPAD','Commerce &amp; warehouse'),
]
S_ICO = '<svg class="login-s" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#0F1B2D"/><path d="M47 18H23Q15 18 15 26Q15 32 23 32H41Q49 32 49 39Q49 46 41 46H14" fill="none" stroke="#FBF8F2" stroke-width="6.5"/><path fill="#C9A23F" d="M8 55C26 54 46 45 59 29C50 47 32 57 10 59Z"/></svg>'
GROC_ICO = '<img class="login-s" src="assets/img/saar-groceries-icon.svg" alt="" width="36" height="36">'
DENPAD_ICO = '<img class="login-s" src="assets/img/denpad-icon.svg" alt="" width="36" height="36">'
def login_ico(url):
    if url.startswith('https://store.'):
        return GROC_ICO
    if url.startswith('https://commerce.'):
        return DENPAD_ICO
    return S_ICO
def login_nav():
    items=''.join(f'<a class="login-item" role="menuitem" href="{u}"><span>{login_ico(u)}</span><span><b>{t}</b><small>{s}</small></span></a>' for u,t,s in LOGIN)
    return ('<div class="login" id="login">'
            '<p class="login-label">Login</p>'
            f'<button class="btn-login" type="button" id="login-btn" aria-expanded="false" aria-haspopup="menu" aria-controls="login-menu">Login {ic("chev","ic chev")}</button>'
            f'<div class="login-panel" id="login-menu" role="menu" aria-labelledby="login-btn">{items}</div></div>')

NAV = [('index.html','Home'),('pathways.html','Value Pathways'),('sell.html','Sell Your Business'),('management.html','Operational Management'),('holdings.html','Our Companies'),('partners.html','Partner Network'),('board.html','Board &amp; Leadership'),('enquiry.html','Contact')]
# Footer Explore column: essentials only (no duplicate Contact; Privacy Notice lives in the bottom legal bar)
FOOT_NAV = [('index.html','Home'),('pathways.html','Value Pathways'),('sell.html','Sell Your Business'),('management.html','Operational Management'),('holdings.html','Our Companies'),('partners.html','Partner Network'),('board.html','Board &amp; Leadership'),('enquiry.html','Enquiry')]
HEADER_NAV = [('index.html','Home'),('pathways.html','Value Pathways'),('holdings.html','Holdings'),('partners.html','Partner Network'),('board.html','Board &amp; Leadership')]
PARTNER_ENQ = 'enquiry.html?source=partner&amp;purpose=Partnership'

def page(fname, title, desc, body, extra_head='', body_class=''):
    url = SITE + '/' + ('' if fname=='index.html' else fname)
    seen_cur = False
    def nav_link(h, t):
        nonlocal seen_cur
        cur = ''
        if h == fname and not seen_cur:
            cur = ' aria-current="page"'
            seen_cur = True
        return f'<a href="{h}"{cur}>{t}</a>'
    links = ''.join(nav_link(h, t) for h, t in HEADER_NAV)
    enq_cur = ' aria-current="page"' if fname=='enquiry.html' else ''
    foot_nav = ''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in FOOT_NAV)
    return f'''<!doctype html>
<html lang="en-GB" class="no-js">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline' https://os.saarholdings.co.uk; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data:; media-src 'self'; connect-src 'self' https://os.saarholdings.co.uk; form-action 'self' https://os.saarholdings.co.uk; base-uri 'self'; object-src 'none'; frame-src 'none'">
<script>if(self!==top){try{top.location.replace(self.location.href)}catch(e){document.documentElement.style.display='none'}}</script>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#FAFAFC" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0B0B0E" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="SAAR Holdings Ltd">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og-image.jpg">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500;1,600&amp;family=Inter:wght@400;500;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css?v=20">
{extra_head}<script defer src="https://os.saarholdings.co.uk/api/analytics/beacon.js" data-site="saarholdings.co.uk"></script>
</head>
<body{f' class="{body_class}"' if body_class else ''}>
<a class="skip" href="#main">Skip to content</a>
<header class="nav"><div class="wrap nav-in">
<a class="brand" href="index.html" aria-label="SAAR Holdings Ltd home"><picture><source srcset="assets/img/logo-dark.svg" media="(prefers-color-scheme: dark)"><img class="logo-light" src="assets/img/logo.svg" alt="SAAR" width="114" height="30"><img class="logo-dark" src="assets/img/logo-dark.svg" alt="" aria-hidden="true" width="114" height="30"></picture></a>
<button class="menu-btn" aria-expanded="false" aria-controls="menu" aria-label="Menu"><i></i><i></i></button>
<nav id="menu" aria-label="Main">{links}<a class="btn btn-sm" href="enquiry.html"{enq_cur}>Enquiry</a>{login_nav()}</nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
<div class="foot-grid">
<div><picture><source srcset="assets/img/logo-dark.svg" media="(prefers-color-scheme: dark)"><img class="logo-light logo-w" src="assets/img/logo.svg" alt="SAAR" width="114" height="30"><img class="logo-dark logo-w" src="assets/img/logo-dark.svg" alt="" aria-hidden="true" width="114" height="30"></picture><p class="tagline">We build. We hold. We grow.</p><p style="margin-top:10px;font-size:.9rem">SAAR Holdings Ltd is based in Glasgow, registered in Scotland, and acquires, operates and grows UK businesses.</p>
<div class="social"><a class="social-in" href="{LINKEDIN}" target="_blank" rel="noopener noreferrer" aria-label="SAAR Holdings on LinkedIn">{LI_SVG}</a><a class="social-x" href="{X_URL}" target="_blank" rel="noopener noreferrer" aria-label="SAAR Holdings on X">{X_SVG}</a></div></div>
<div><h4>Explore</h4><ul>{foot_nav}</ul></div>
<div><h4>Contact</h4><ul>
<li><a href="mailto:director@saarholdings.co.uk">director@saarholdings.co.uk</a></li>
<li><a href="mailto:operations@saarholdings.co.uk">operations@saarholdings.co.uk</a></li>
<li><a href="tel:+447359574175">+44 7359 574175</a></li>
<li>We reply within one working day.</li><li>Based in Glasgow, registered in Scotland</li></ul></div>
<div><h4>Group companies</h4><ul class="companies">
<li><a href="https://find-and-update.company-information.service.gov.uk/company/SC878352" target="_blank" rel="noopener noreferrer">SAAR Holdings Ltd<small>Company no. SC878352</small></a></li>
<li><a href="https://find-and-update.company-information.service.gov.uk/company/SC890711" target="_blank" rel="noopener noreferrer">SAAR Convenience Store Ltd<small>Company no. SC890711</small></a></li>
<li><a href="https://find-and-update.company-information.service.gov.uk/company/15634953" target="_blank" rel="noopener noreferrer">DENPAD Ltd<small>Portfolio company</small></a></li></ul></div>
</div>
<div class="reg"><div><span>&copy; <span id="yr">2026</span> SAAR Holdings Ltd</span><span>Based in Glasgow, registered in Scotland</span><span><a href="privacy.html">Privacy Notice</a></span></div></div>
</div></footer>
<script src="assets/js/config.js?v=6"></script>
<script src="assets/js/site.js?v=11" defer></script>
</body>
</html>
'''

def img(name, alt, eager=False, cls=''):
    return f'<img src="assets/img/{name}.webp" alt="{alt}" {"fetchpriority=\"high\"" if eager else "loading=\"lazy\""} decoding="async"{(" class=\""+cls+"\"") if cls else ""}>'

def mesh(): return '<div class="mesh" aria-hidden="true"><span class="b1"></span><span class="b2"></span><span class="b3"></span></div>'

def band(title, text, href, label):
    return f'''<section class="sec" style="padding-top:0"><div class="wrap"><div class="band reveal"><span class="icb b-navy">{ic("handshake")}</span><div><h2 style="font-size:clamp(1.6rem,2.6vw,2.2rem)">{title}</h2><p>{text}</p></div><a class="btn" href="{href}">{label} {ic("arrow","ic ic-sm")}</a></div></div></section>'''

# ---------------- HOME ----------------
# icon, title, lines, image (under assets/img/), icon tone, optional alt
SECTORS = [
 ('store','Food &amp; Hospitality',['Branded convenience stores','Bakery and café','Wraps and quick-service food','Food manufacturing'],'sector-food-hospitality.jpg','food','Artisan café counter with bread, pastries and wraps'),
 ('heart','Healthcare &amp; Care',['Care homes and home care','Healthcare staffing','Clinics and pharmacy-adjacent services'],'sectors/healthcare.webp','care'),
 ('home','Property &amp; Lettings',['Commercial and retail property','Residential lettings','Lease-to-own structures'],'sectors/property.webp','property'),
 ('truck','Logistics &amp; Q-Commerce',['Last-mile and rapid delivery','Dark-store fulfilment','Group distribution'],'sectors/logistics.webp','logistics'),
 ('brief','Professional Services',['Lease negotiation','Deal finance','Due diligence'],'places/george-square.webp','pro'),
 ('factory','Manufacturing',['Food','Cardboard and paper','Toilet tissue rolls'],'sectors/manufacturing.webp','mfg'),
 ('bus','Transportation',['Passenger and goods transport','Fleet operations'],'sectors/transport.webp','transport'),
 ('ship','Trading &amp; Shipping',['Import and export trading','Freight and shipping services'],'sectors/shipping.webp','ship'),
 ('bag','Retail Stores',['High-street and neighbourhood retail','Franchise formats'],'places/buchanan-street.webp','retail'),
 ('cart','E-commerce / Online Selling',['Online retail brands','Marketplace selling'],'sectors/ecommerce.webp','ecom'),
]
def sector_card(icon, title, lines, image, tone, alt=''):
    items = ''.join(f'<li>{line}</li>' for line in lines)
    return f'<article class="card sector reveal s-{tone}"><div class="sector-photo"><img src="assets/img/{image}" alt="{alt}"></div><div class="sector-body"><span class="icb tone-{tone}">{ic(icon)}</span><h3>{title}</h3><ul class="mini">{items}</ul></div></article>'

def metric(key, label, sub_attr, icon, tone, feature=False, sub='', detail='', href='', hlabel=''):
    link = f'<a class="metric-go" href="{href}">{hlabel} {ic("arrow","ic ic-sm")}</a>' if href else ''
    path = f'<p class="metric-path" data-path="{key}" hidden></p>' if key != 'valuation' else ''
    vlabel = ' data-vlabel' if key=='valuation' else ''
    note = f' data-n="{sub_attr}"' if sub_attr else ''
    return (
      f'<article class="metric{" feature" if feature else ""}" id="metric-{key}" data-metric="{key}">'
      f'<button type="button" class="metric-toggle" aria-expanded="false" aria-controls="md-{key}">'
      f'<span class="metric-top"><span class="icb {tone}">{ic(icon)}</span><span class="metric-chev" aria-hidden="true">{ic("chev")}</span></span>'
      f'<span class="k" data-m="{key}">0</span><span class="l"{vlabel}>{label}</span><span class="s"{note}>{sub}</span></button>'
      f'<div class="metric-detail" id="md-{key}"><div class="metric-detail-in">{path}<p>{detail}</p>{link}</div></div></article>'
    )

home_body = f'''
<section class="hero">
<div class="hero-media" aria-hidden="true"><img src="assets/img/hero-clyde-poster.webp" alt="" fetchpriority="high"><video autoplay muted loop playsinline preload="none" poster="assets/img/hero-clyde-poster.webp"><source src="assets/img/hero-clyde.webm" type="video/webm"><source src="assets/img/hero-clyde.mp4" type="video/mp4"></video></div>
<div class="wrap">
<p class="eyebrow anim">SAAR Holdings Ltd · Glasgow</p>
<h1 class="anim d1">We build. We hold. <em>We grow.</em></h1>
<p class="lede anim d2">A Glasgow holding company that acquires, operates and grows UK businesses, from convenience retail to e-commerce.</p>
<div class="cta-row anim d3"><a class="btn" href="pathways.html">Sell or hand over your business {ic("arrow","ic ic-sm")}</a><a class="btn btn-ghost" href="partners.html">Join the partner network</a></div>
<div class="chips anim d4"><a class="chip t-red" href="pathways.html#acquire">{ic("search")}Acquire</a><a class="chip t-navy" href="pathways.html#operate">{ic("cpu")}Operate</a><a class="chip t-green" href="pathways.html#grow">{ic("trend")}Grow</a><a class="chip t-teal" href="enquiry.html#contact">{ic("pin")}Based in Glasgow</a></div>
</div></section>

<section class="sec" id="achievements"><div class="wrap">
<div class="sec-head"><p class="eyebrow">Achievement board</p><h2>Our progress, <em>in numbers</em></h2><p class="muted">Switch between where we are today and where we are heading.</p></div>
<div class="board reveal" id="board">
<div class="board-top"><div class="tabs" role="tablist" aria-label="Year"><button class="tab" role="tab" data-year="2026" aria-selected="true">2026</button><button class="tab" role="tab" data-year="2027" aria-selected="false">2027 Targets</button></div><p class="board-note">Position at December 2026</p></div>
<div class="metrics">
{metric('evaluated','Businesses evaluated','','search','tone-eval', sub='UK businesses screened and assessed', detail='Screened for acquisition, management or growth.', href='pathways.html#acquire', hlabel='See how we acquire')}
{metric('companies','Active companies','companiesNote','building','tone-co', sub='SAAR Convenience Store Ltd and DENPAD Ltd', detail='The companies trading in the group today.', href='holdings.html#active', hlabel='See active companies')}
{metric('projects','Running projects','projectsNote','rocket','tone-proj', sub='Wrap Republic and Morning Crumbs, plus SAAR Intelligence in development', detail='Brands and software we are building beside the trading companies.', href='holdings.html#projects', hlabel='See running projects')}
{metric('team','People across the group','','users','tone-team', sub='Directors, operators and specialists', detail='The people who run SAAR and its companies.', href='board.html', hlabel='Meet the board')}
{metric('partners','Allied partners','','handshake','tone-part', sub='Law, accounting, finance, healthcare and industry', detail='Law, accounting, finance, healthcare and industry, alongside the group.', href='partners.html', hlabel='Meet the network')}
{metric('reach','Countries of reach','','globe','tone-reach', sub='Through our operations and allied firms', detail='Countries reached through our operations and allied firms. The reach panel shows the same figure.')}
{metric('valuation','Total group valuation','','pie','tone-val', feature=True, sub='Combined valuation of the SAAR group', detail='Combined valuation of the SAAR group. A 2027 target is not published.')}
</div>
<div class="board-foot">
<div class="chart-box"><h3>Growth path: 2026 to 2027 target</h3><div class="bars">
<button type="button" class="bar-row" data-bar="evaluated" aria-controls="metric-evaluated" aria-pressed="false"><span>Evaluated</span><span class="bar-track"><span class="bar-b"></span><span class="bar-a"></span><b></b></span></button>
<button type="button" class="bar-row" data-bar="companies" aria-controls="metric-companies" aria-pressed="false"><span>Companies</span><span class="bar-track"><span class="bar-b"></span><span class="bar-a"></span><b></b></span></button>
<button type="button" class="bar-row" data-bar="team" aria-controls="metric-team" aria-pressed="false"><span>Team</span><span class="bar-track"><span class="bar-b"></span><span class="bar-a"></span><b></b></span></button>
<button type="button" class="bar-row" data-bar="partners" aria-controls="metric-partners" aria-pressed="false"><span>Partners</span><span class="bar-track"><span class="bar-b"></span><span class="bar-a"></span><b></b></span></button>
</div><div class="legend"><span><i class="lg-now"></i>2026</span><span><i class="lg-next"></i>2027 target</span></div><p class="chart-hint">Select a card or a bar to trace that figure.</p></div>
<div class="reach" id="reach-panel"><h3>Reach</h3><div class="big"><span data-m="reach">30+</span></div><p class="muted" style="font-size:.9rem">countries connected to the group</p><ul><li>{ic("globe")}Countries covered by our network</li><li>{ic("layers")}Operations across UK sectors</li><li>{ic("handshake")}Allied firms on call</li></ul><svg class="globe" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width=".6">{I["globe"]}</svg></div>
</div></div>
</div></section>

<section class="sec sec-tint"><div class="wrap">
<div class="sec-head"><p class="eyebrow">Sectors</p><h2>Where we <em>build value</em></h2><p class="muted">Ten sectors we acquire into, operate in or support through our partner network.</p></div>
<div class="grid g5">
{''.join(sector_card(*row) for row in SECTORS)}
</div></div></section>

<section class="sec"><div class="wrap">
<div class="sec-head"><p class="eyebrow">Work with us</p><h2>Two pathways, <em>one partner</em></h2></div>
<div class="grid g3">
<a class="card teaser reveal" href="pathways.html#operational"><div class="photo">{img('places/st-vincent','St Vincent Street commercial buildings in Glasgow')}</div><div class="body"><span class="badge">Pathway 1</span><h3>Operational Management</h3><p>Keep your business. We run it for you, from staff to systems to accounts.</p><span class="link-arrow">See how it works {ic("arrow","ic ic-sm")}</span></div></a>
<a class="card teaser reveal" href="pathways.html#acquisitions"><div class="photo">{img('places/st-vincent-corner','Sandstone commercial building on St Vincent Street, Glasgow')}</div><div class="body"><span class="badge">Pathway 2</span><h3>Strategic Acquisitions</h3><p>Ready to sell? A clean buyout, usually completed in 30 to 90 days.</p><span class="link-arrow">See the timeline {ic("arrow","ic ic-sm")}</span></div></a>
<a class="card teaser reveal" href="partners.html"><div class="photo">{img('places/finnieston-crane','The Finnieston Crane and the Clyde Arc in Glasgow')}</div><div class="body"><span class="badge">Network</span><h3>Partner Network</h3><p>Lawyers, accountants, financiers and specialists who work alongside us.</p><span class="link-arrow">Meet the network {ic("arrow","ic ic-sm")}</span></div></a>
</div></div></section>
{band('Have a business, a deal or an idea?','Tell us in three quick steps. A director replies within one working day.','enquiry.html','Start an enquiry')}
'''
org_ld = {"@context":"https://schema.org","@type":"Organization","name":"SAAR Holdings Ltd","alternateName":"SAAR","url":SITE+"/","logo":SITE+"/assets/img/logo.svg","slogan":"We build. We hold. We grow.","email":"director@saarholdings.co.uk","telephone":"+44 7359 574175","address":{"@type":"PostalAddress","addressLocality":"Glasgow","addressRegion":"Scotland","addressCountry":"GB"},"identifier":"SC878352","founder":[{"@type":"Person","name":"Harish Manderna","url":"https://harishmanderna.com"},{"@type":"Person","name":"Asif Raza"}],"sameAs":[LINKEDIN,X_URL],"subOrganization":[{"@type":"Organization","name":"SAAR Convenience Store Ltd","identifier":"SC890711"}]}
home_ld = '<script type="application/ld+json">'+json.dumps(org_ld)+'</script>\n'

# ---------------- PATHWAYS ----------------
OP_FLOW = [('search','Assess','We review the business, its people and its numbers.',''),('file','Agree','Sign a Management Services Agreement with clear terms.',''),('key','Take command','SAAR runs operations, staff, systems and filings.',''),('trend','Turn around','We fix what is broken and grow what works.','grow'),('swap','Review &amp; renew','12 to 36 months, rolling. You stay the owner.','')]
TAKE = [
 ('users','Operations &amp; staff','c-amber','We run day-to-day operations, rotas and people management, keeping service standards high.'),
 ('cpu','Systems','c-blue','We put clear systems, reporting and controls in place so you can see exactly how the business is doing.'),
 ('file','Filing accounts','c-green','We keep the books, filings and accounts accurate and on time, working with trusted accountants.'),
 ('trend','Turnaround','c-violet','We fix what is holding the business back and grow revenue, margins and long-term value.'),
]
TAKE_HTML = ''.join(f'<button type="button" class="take-tile {c}" aria-pressed="false" aria-controls="take-detail" data-title="{t}" data-detail="{d}"><span class="tk-badge">{ic(i)}</span><span class="tk-label">{t}</span></button>' for i,t,c,d in TAKE)
FLOW_TONES = ['ft-1','ft-2','ft-3','ft-4','ft-5']
FLOW_DETAIL = [
 'We review the business, its people, its systems and its numbers, then share an honest view of where it stands and what can improve.',
 'You sign a Management Services Agreement with clear terms, fees and responsibilities. You stay the owner throughout.',
 'SAAR takes over day-to-day command: operations, staff, systems and filings, with regular reporting back to you.',
 'We fix what is broken and grow what works, improving performance step by step.',
 'Every 12 to 36 months we review progress together and renew on a rolling basis. You stay the owner.',
]
def flow_item(n, icon, title, text, anchor):
    kicker = '<p class="step-kicker">Grow</p>' if anchor == 'grow' else ''
    ident = f' id="{anchor}"' if anchor else ''
    on = 'true' if n == 1 else 'false'
    plain = title.replace('&amp;','and')
    return (f'<li{ident} class="{FLOW_TONES[n-1]}"><button type="button" class="flow-btn" aria-pressed="{on}" aria-controls="flow-detail" data-step="{n}" data-title="Step {n} · {plain}" data-detail="{FLOW_DETAIL[n-1]}">'
            f'<span class="node">{ic(icon)}</span><span class="flow-txt">{kicker}<h4>{title}</h4><p>{text}</p></span></button></li>')
OP_HTML = ''.join(flow_item(n, *step) for n, step in enumerate(OP_FLOW, 1))
ACQ = [('Valuation','Week 1','An independent view of what the business is worth.'),('Deal structuring','Week 1–2','The right mix of terms for seller and buyer.'),('Heads of terms','Week 2–3','Key terms agreed in writing before diligence starts.'),('Due diligence','Week 3–8','Financial, legal and operational checks with our partners.'),('Completion','Week 6–12','Contracts signed and ownership transferred.'),('Takeover &amp; TUPE','Day one','Staff transfer under TUPE, with a smooth handover.')]
TL_DETAIL = [
 'SAAR and our finance partners assess the accounts, trading and assets to give a fair, independent valuation.',
 'We agree price, payment structure and terms that protect both seller and buyer.',
 'Heads of terms record the agreed price and key conditions in writing, so diligence starts on a clear basis.',
 'Our legal, financial and operational partners check the records, contracts, staff and compliance in detail.',
 'Sale contracts are signed, funds move and ownership transfers cleanly to SAAR.',
 'Staff transfer to SAAR under TUPE, and we take over operations smoothly from day one.',
]
path_body = f'''
<section class="phero">{mesh()}<div class="wrap">
<p class="eyebrow anim">Value pathways</p><h1 class="anim d1">Two ways we <em>create value</em></h1>
<p class="lede anim d2">Keep your business and let us run it, or sell it to us cleanly. Pick the route that fits you.</p>
<div class="chooser anim d3">
<button class="choice" aria-pressed="false" data-href="#operational" data-answer="<b>Operational Management</b> fits you: you keep ownership and we take over the running."><span class="icb b-navy">{ic("key")}</span><div><b>I want to keep my business</b><span>but I need help running it, or I want to step back.</span></div></button>
<button class="choice" aria-pressed="false" data-href="#acquisitions" data-answer="<b>Strategic Acquisitions</b> fits you: a full buyout with a clear timeline."><span class="icb b-red">{ic("handshake")}</span><div><b>I want to sell my business</b><span>and hand it to a buyer who will grow it.</span></div></button>
</div>
<div class="answer" id="answer" hidden><p></p><a class="link-arrow" href="#">Show me {ic("arrow","ic ic-sm")}</a></div>
</div></section>

<section class="sec" id="operational"><div class="wrap">
<div class="split" id="operate" style="margin-bottom:56px"><div class="reveal"><p class="eyebrow">Pathway 1</p><h2>Operational <em>Management</em></h2><p class="muted">For owners who want to keep their asset but need professional command, or who want to step back or retire. SAAR takes over management under a Management Services Agreement and runs everything.</p>
<div class="take" role="group" aria-label="What SAAR takes on">{TAKE_HTML}</div>
<div class="take-detail" id="take-detail" aria-live="polite"><span class="tk-ic" aria-hidden="true"></span><p><b></b><span></span></p></div></div>
<figure class="photo reveal" style="aspect-ratio:4/3">{img('places/sarti','Sarti restaurant on a Glasgow street corner')}<figcaption>You own it. We run it.</figcaption></figure></div>
<div class="flow-wrap"><ol class="flow"><span class="flow-prog" aria-hidden="true"></span>{OP_HTML}</ol>
<div class="flow-detail ft-1" id="flow-detail" aria-live="polite"><span class="fd-k">Step 1 · Assess</span><p>We review the business, its people, its systems and its numbers, then share an honest view of where it stands and what can improve.</p></div></div>
<div class="facts">
<div class="fact reveal"><span class="icb b-amber">{ic("pie")}</span><div><b>Fee + performance share</b><span>We earn more only when you do.</span></div></div>
<div class="fact reveal"><span class="icb b-green">{ic("shield")}</span><div><b>Minimal or no equity</b><span>Ownership stays with you.</span></div></div>
<div class="fact reveal"><span class="icb b-indigo">{ic("clock")}</span><div><b>12 to 36 months</b><span>Typical term, rolling.</span></div></div>
</div>
<div class="cta-row"><a class="btn" href="management.html">Talk about management {ic("arrow","ic ic-sm")}</a></div>
</div></section>

<section class="sec sec-tint" id="acquisitions"><div class="wrap">
<div class="sec-head c" id="acquire"><p class="eyebrow">Pathway 2</p><h2>Strategic <em>Acquisitions</em></h2><p class="muted">A full buyout, handled end to end with our legal and finance partners.</p></div>
<ol class="tl"><span class="fill" aria-hidden="true"></span>{''.join(f'<li class="reveal tlc-{n}"><span class="dot">{n}</span><div class="card tl-card"><button type="button" class="tl-btn" aria-expanded="false" aria-controls="tl-more-{n}"><span class="tl-h"><span class="tl-t">{t}</span><small class="wk">{w}</small></span><span class="tl-p">{p}</span><span class="tl-chev" aria-hidden="true">{ic("chev","ic ic-sm")}</span></button><div class="tl-more" id="tl-more-{n}"><div class="tl-more-in"><p>{TL_DETAIL[n-1]}</p></div></div></div></li>' for n,(t,w,p) in enumerate(ACQ,1))}</ol>
<div class="clock reveal"><div class="k">30–90</div><p><b style="color:#fff">days to completion, typically.</b><br>Every deal is different; we agree the timetable with you at heads of terms.</p></div>
<div class="cta-row" style="justify-content:center"><a class="btn" href="sell.html">Talk about selling {ic("arrow","ic ic-sm")}</a></div>
</div></section>
{band('Not sure which pathway fits?','Tell us about your business and we will recommend the right route.','enquiry.html','Ask a director')}
'''

# ---------------- HOLDINGS ----------------
hold_body = f'''
<section class="phero">{mesh()}<div class="wrap">
<p class="eyebrow anim">Holdings</p><h1 class="anim d1">A Portfolio Built <em>to Compound</em></h1>
<p class="lede anim d2">Operating companies, a technology engine, new food brands and a clear pipeline.</p>
<div class="chips anim d3"><a class="chip t-navy" href="#active">{ic("building")}Active companies</a><a class="chip t-indigo" href="#intelligence">{ic("cpu")}SAAR Intelligence</a><a class="chip t-amber" href="#projects">{ic("rocket")}Projects</a><a class="chip t-green" href="#pipeline">{ic("flag")}Pipeline</a></div>
</div></section>

<section class="sec" id="active"><div class="wrap">
<div class="sec-head"><p class="eyebrow">Active companies</p><h2>Trading <em>today</em></h2></div>
<div class="grid g2">
<article class="card hold hold-shop reveal"><div class="photo"><img src="assets/img/saar-groceries-heathhall-exterior.jpg" alt="SAAR Groceries storefront at Heathhall, Dumfries, with the Morning Crumbs window decal" loading="lazy" decoding="async"></div><div class="body"><span class="badge live">Active</span><h3>SAAR Convenience Store Ltd</h3><p>UK convenience retail under the Morrisons Daily franchise: groceries, fresh and chilled food, bakery, household essentials and everyday services for local communities.</p><div class="meta"><span>Subsidiary</span><span>Convenience retail</span><span>Company no. SC890711</span></div></div></article>
<article class="card hold reveal"><div class="photo"><img src="assets/img/ecommerce.svg" alt="Illustration of an online store with parcels ready to ship" loading="lazy"></div><div class="body"><span class="badge live">Active</span><h3>DENPAD Ltd</h3><p>A UK e-commerce and online retail business. SAAR is a minority shareholder and works alongside its directors on growth, range and operations.</p><div class="meta"><span>Portfolio company</span><span>E-commerce</span><span>Minority stake</span></div></div></article>
</div></div></section>

<section class="sec" id="intelligence" style="padding-top:0"><div class="wrap">
<div class="dark reveal"><div class="body"><p class="eyebrow">SAAR Intelligence</p><h2>The operating brain</h2><p>Proprietary EPOS and store-intelligence software we are building for our convenience stores: one system that sees stock, prices and demand in real time.</p>
<div class="modules"><div class="mod">{ic("trend")}Demand</div><div class="mod">{ic("box")}Procurement</div><div class="mod">{ic("tag")}Pricing</div><div class="mod">{ic("cart")}Basket</div><div class="mod">{ic("truck")}Delivery</div><div class="mod">{ic("chart")}KPIs</div></div>
<span class="badge dev" style="margin-top:6px">In development</span></div>
<div class="photo"><img src="assets/img/saar-intelligence.jpg" alt="SAAR AI engine visual" loading="lazy" decoding="async"></div></div>
</div></section>

<section class="sec sec-tint" id="projects"><div class="wrap">
<div class="sec-head"><p class="eyebrow">Projects</p><h2>New brands in <em>the making</em></h2><p class="muted">Both are at concept stage.</p></div>
<div class="proj reveal">
<div class="gal"><figure class="photo">{img('wrap-storefront','Wrap Republic storefront concept with neon signage')}</figure><figure class="photo">{img('wrap-interior','Wrap Republic interior concept with brick walls')}</figure><figure class="photo">{img('kitchen','Chef grilling a wrap over open flame')}</figure></div>
<div><span class="badge">Concept stage</span><h2 style="margin-top:12px">Wrap Republic</h2><p class="muted">Bold flavours, global roots. A street-food wrap brand designed for high-street sites and delivery.</p>
<div class="lines">
<div class="line">{ic("flame")}<div><b>Wrap Republic Original</b><span>Grilled wraps, loaded boxes and house sauces.</span></div></div>
<div class="line">{ic("bowl")}<div><b>Republic Bowls</b><span>High-protein grain and salad bowls for lunch.</span></div></div>
<div class="line">{ic("moon")}<div><b>Midnight Republic</b><span>A late-evening delivery menu.</span></div></div>
</div><div class="swatches"><span class="sw"><i style="background:#C8321E"></i>Fire red</span><span class="sw"><i style="background:#F2B233"></i>Saffron</span><span class="sw"><i style="background:#1E2433"></i>Charcoal</span></div></div>
</div>
<div class="proj rev reveal">
<div class="gal gal-single"><figure class="photo"><img src="assets/img/mc-packaging-fox.webp" alt="Morning Crumbs branded coffee cups, pastry bag and box of croissants and cinnamon buns" loading="lazy" decoding="async"></figure></div>
<div><span class="badge">Concept stage</span><h2 style="margin-top:12px">Morning Crumbs</h2><p class="muted">An artisan buns-and-coffee concept for morning commuters, with its own illustrated mascot, loyalty card and takeaway packaging.</p>
<div class="lines">
<div class="line">{ic("coffee")}<div><b>Coffee &amp; buns</b><span>Fresh bakes and speciality coffee to go.</span></div></div>
<div class="line">{ic("heart")}<div><b>Loyalty card</b><span>A reason to come back every morning.</span></div></div>
<div class="line">{ic("box")}<div><b>Takeaway packaging</b><span>A warm, illustrated brand system.</span></div></div>
</div><div class="swatches"><span class="sw"><i style="background:#4A2C21"></i>Espresso brown</span><span class="sw"><i style="background:#F4C6CF"></i>Blush pink</span><span class="sw"><i style="background:#EFE3CC"></i>Oat cream</span></div></div>
</div>
</div></section>

<section class="sec" id="pipeline"><div class="wrap">
<div class="sec-head"><p class="eyebrow">Future pipeline</p><h2>What comes <em>next</em></h2></div>
<div class="grid g3">
<article class="card pipe reveal"><span class="icb b-amber">{ic("truck")}</span><span class="badge">Pipeline</span><h3>SAAR Deliveries</h3><p>Rapid local delivery from our stores.</p></article>
<article class="card pipe reveal"><span class="icb b-blue">{ic("box")}</span><span class="badge">Pipeline</span><h3>SAAR Logistics</h3><p>Group distribution and wholesale buying.</p></article>
<article class="card pipe reveal"><span class="icb b-rust">{ic("factory")}</span><span class="badge">Pipeline</span><h3>SAAR Manufacturing</h3><p>Food, cardboard, paper and tissue production.</p></article>
</div></div></section>
{band('Want to join the portfolio?','Whether you are selling, partnering or investing, start with a short enquiry.','enquiry.html','Start an enquiry')}
'''

# ---------------- PARTNERS ----------------
# icon, number, title, service points, image under assets/img/, badge tone
COUNTS = [
 ('scale',5,'Law firms',['Commercial leases','TUPE and employment','Licensing','Buying and selling a business','Due diligence'],'partners/law.webp','law'),
 ('calc',2,'Accounting firms',['Tax','Accounts','Audit','Payroll','Business advisory'],'partners/accounting.webp','accounts'),
 ('bank',3,'Finance providers',['Acquisition finance','Working capital','Asset finance','Invoice finance','Commercial mortgages'],'partners/finance.webp','finance'),
 ('stetho',6,'Healthcare professionals',['Care-sector compliance','Care specialists','Clinical consultants','Healthcare acquisitions'],'sectors/healthcare.webp','care'),
 ('wrench',20,'Industry specialists',['Operations','Systems','Logistics','Hospitality and food service','Manufacturing and transport'],'sectors/logistics.webp','ops'),
 ('compass',5,'Consultants',['Strategy','Turnaround','M&amp;A advice','Business sales and valuation'],'places/st-vincent-facade.webp','consult'),
]

# How SAAR and its portfolio companies PAY partners (partners never pay SAAR). Source: Strategic Partnership Prospectus, section 5.
WAYS = [
 dict(key='assignment', n='01', icon='file', tone='b-navy', model='Model A', title='Per assignment',
  card='We pay for each defined piece of work: audits, diligence sprints and contract work, at your standard rates.',
  lead='SAAR or one of our portfolio companies pays you for each specific task or project. It suits specialists who prefer a defined scope: you agree the work and your fee up front, and there is no ongoing commitment on either side.',
  points=['Single, defined engagements','Paid at your standard rates','No ongoing commitment','Ideal for specialist advisory'],
  facts=[('Revenue','Variable'),('Commitment','None'),('Deal access','Standard')],
  eg='Audits, diligence sprints and contract work.'),
 dict(key='retainer', n='02', icon='clock', tone='b-teal', model='Model B', title='Monthly retainer',
  card='A fixed monthly fee from us for standing support across the portfolio, with priority response.',
  lead='We pay you a fixed monthly fee for ongoing support across our portfolio companies. It gives you predictable income and priority access to new deals, and gives us a dependable specialist on call.',
  points=['Predictable monthly revenue','Priority access to new deals','Bundled service packages','Long-term relationship'],
  facts=[('Revenue','Fixed'),('Commitment','Defined term'),('Deal access','Priority')],
  eg='Annual accounts, compliance reviews and legal updates for portfolio companies.'),
 dict(key='equity', n='03', icon='pie', tone='b-amber', model='Model C', title='Profit share / equity',
  card='A share in the upside when you are embedded in a long-term programme, alongside your fees.',
  lead='You take a stake in a portfolio company you support, so your reward grows with the business. It usually sits alongside your professional fees. Each arrangement is agreed individually after full due diligence, and any co-investment is optional, specific to one deal and never a charge for joining.',
  points=['Equity participation','Profit share arrangements','Capital appreciation potential','Strategic partner status'],
  facts=[('Revenue','Variable plus capital'),('Commitment','Investment horizon'),('Deal access','Exclusive')],
  eg='A specialist who supports a business we acquire and earns service fees plus an equity share.'),
]
def way_card(w):
    return (f'<button type="button" class="card way reveal" data-way="{w["key"]}" aria-haspopup="dialog" aria-controls="way-{w["key"]}">'
            f'<span class="n">{w["n"]}</span><span class="icb {w["tone"]}">{ic(w["icon"])}</span><h3>{w["title"]}</h3><p>{w["card"]}</p>'
            f'<span class="link-arrow">What this means {ic("arrow","ic ic-sm")}</span></button>')
def way_dialog(w):
    pts = ''.join(f'<li>{ic("check","ic ic-sm")}<span>{p}</span></li>' for p in w['points'])
    facts = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in w['facts'])
    k = w['key']
    return (f'<dialog class="wdlg" id="way-{k}" aria-labelledby="way-{k}-t" aria-describedby="way-{k}-d">'
            f'<div class="wd-card">'
            f'<button class="wd-x" type="button" data-close aria-label="Close">{ic("x","ic ic-sm")}</button>'
            f'<div class="wd-head"><span class="icb {w["tone"]}">{ic(w["icon"])}</span><div><p class="eyebrow">{w["model"]} · how we pay you</p><h3 id="way-{k}-t">{w["title"]}</h3></div></div>'
            f'<p class="wd-lead" id="way-{k}-d">{w["lead"]}</p>'
            f'<ul class="wd-list">{pts}</ul>'
            f'<dl class="wd-facts">{facts}</dl>'
            f'<p class="wd-eg"><b>For example:</b> {w["eg"]}</p>'
            f'<div class="wd-cta"><a class="btn btn-sm" href="{PARTNER_ENQ}">Become a partner {ic("arrow","ic ic-sm")}</a><button class="btn btn-sm btn-ghost" type="button" data-close>Close</button></div>'
            f'</div></dialog>')

# "Why partner with SAAR Holdings?" comparison, from the prospectus (section 3).
VS = [('tag','Expensive marketing costs','Zero marketing spend required','b-red'),
      ('target','Unpredictable lead quality','Vetted, real businesses','b-blue'),
      ('link','One-off project work','Long-term relationships','b-green'),
      ('shield','Chasing invoices','Reliable payment','b-amber'),
      ('pie','No investment access','Exclusive co-investment','b-violet')]
OKSVG = '<svg class="vs-ok" viewBox="0 0 24 24" aria-hidden="true"><circle class="vs-ring" cx="12" cy="12" r="11"/><path class="vs-tick" pathLength="1" d="M7 12.5l3.3 3.3L17 9"/></svg>'
NOSVG = '<svg class="vs-no" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11"/><path d="M8.5 8.5l7 7M15.5 8.5l-7 7"/></svg>'
vs_rows = ''.join(
  f'<li class="vs-row" style="--i:{i}"><div class="vs-old">{NOSVG}<span class="vs-tag">Traditional</span><span class="vs-t"><span class="sr">Traditional: </span>{a}</span></div>'
  f'<div class="vs-mid" aria-hidden="true">{ic("arrow","ic ic-sm")}</div>'
  f'<div class="vs-new"><span class="icb {tone}">{ic(ic_)}</span>{OKSVG}<span class="vs-tag">With SAAR</span><span class="vs-t"><span class="sr">With SAAR: </span>{b}</span></div></li>'
  for i,(ic_,a,b,tone) in enumerate(VS))

part_body = f'''
<section class="phero">{mesh()}<div class="wrap split">
<div><p class="eyebrow anim">Partner network</p><h1 class="anim d1">Experts who <em>build with us</em></h1><p class="lede anim d2">A trusted bench of professionals who work on our deals and our companies.</p><div class="cta-row anim d3"><a class="btn" href="{PARTNER_ENQ}">Become a partner {ic("arrow","ic ic-sm")}</a></div></div>
<figure class="photo anim d2" style="aspect-ratio:4/3">{img('places/clyde-crane','The Clyde and the Finnieston Crane in Glasgow',True)}</figure>
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head c"><p class="eyebrow">The network</p><h2>Who is <em>on the bench</em></h2></div>
<div class="counts">{''.join(f'<article class="card count reveal c-{tone}"><div class="count-photo"><img src="assets/img/{img}" alt=""></div><div class="count-body"><span class="icb">{ic(i)}</span><div class="k" data-count="{n}">{n}</div><h3>{t}</h3><ul class="mini">{"".join("<li>"+x+"</li>" for x in pts)}</ul></div></article>' for i,n,t,pts,img,tone in COUNTS)}</div>
<p class="total">{ic("users")}<b data-count="41">41</b> partners across six disciplines</p>
</div></section>

<section class="sec sec-tint why" id="why-partner"><div class="wrap">
<div class="sec-head c"><p class="eyebrow">Why partner with SAAR Holdings?</p><h2>Better clients, <em>less chasing</em></h2>
<p class="muted">Every business we manage or acquire needs professional services. Here is how working with us compares with winning clients the traditional way.</p></div>
<div class="vs reveal" id="vs">
<div class="vs-head" aria-hidden="true"><div class="vs-hold">Traditional client acquisition</div><div class="vs-hmid"></div><div class="vs-hsaar"><picture><source srcset="assets/img/logo-dark.svg" media="(prefers-color-scheme: dark)"><img class="logo-light" src="assets/img/logo.svg" alt="" width="76" height="20"><img class="logo-dark" src="assets/img/logo-dark.svg" alt="" aria-hidden="true" width="76" height="20"></picture><span>Strategic partnership</span></div></div>
<ul class="vs-rows">{vs_rows}</ul>
</div>
<div class="grid g3 why-trio">
<article class="card reveal"><span class="icb b-red">{ic("trend")}</span><h3>Steady live deal flow</h3><p>A steady flow of live acquisitions and turnarounds that need expert support.</p></article>
<article class="card reveal"><span class="icb b-green">{ic("check")}</span><h3>Clear scopes, prompt decisions</h3><p>You know what is needed, who decides and when, so work starts without delay.</p></article>
<article class="card reveal"><span class="icb b-indigo">{ic("handshake")}</span><h3>Long-term relationships</h3><p>Portfolio companies need ongoing support, which turns one project into recurring work.</p></article>
</div>
<div class="cta-row" style="justify-content:center"><a class="btn" href="{PARTNER_ENQ}">Become a partner {ic("arrow","ic ic-sm")}</a></div>
</div></section>
<section class="sec" id="how-we-pay"><div class="wrap">
<div class="sec-head c"><p class="eyebrow">How we pay partners</p><h2>Free to join.<br><em>Three ways we pay you.</em></h2>
<p class="muted">Joining the network costs nothing. These are the ways SAAR and our portfolio companies pay partners for their work. Select a card to see what each one means.</p></div>
<div class="grid g3">
{''.join(way_card(w) for w in WAYS)}
</div>
<p class="way-note reveal">{ic("shield","ic ic-sm")}<span>Joining is free and partners never pay SAAR. Prefer a referral or revenue-share arrangement? <a href="{PARTNER_ENQ}">Talk to us</a> and we will discuss it.</span></p>
</div></section>

<section class="sec sec-tint" id="how-joining-works"><div class="wrap">
<div class="sec-head c"><p class="eyebrow">How joining works</p><h2>Four steps, <em>and joining is free</em></h2>
<p class="muted">Becoming a SAAR Holdings Strategic Partner is straightforward. There is no joining fee, subscription or other charge for partners to pay.</p></div>
<div class="grid g4">
<article class="card reveal"><span class="n">01</span><span class="icb b-navy">{ic("file")}</span><h3>Review the prospectus</h3><p>Read how the network works, the benefits, and whether Strategic Partnership fits your practice.</p></article>
<article class="card reveal"><span class="n">02</span><span class="icb b-teal">{ic("mail")}</span><h3>Schedule a discussion</h3><p>Contact us to arrange a conversation about your expertise, preferred engagement model and how we might work together. No obligation.</p></article>
<article class="card reveal"><span class="n">03</span><span class="icb b-amber">{ic("key")}</span><h3>Sign a Strategic Partnership Agreement</h3><p>If there is mutual interest, we draft a Strategic Partnership Agreement covering terms, services and commercial arrangements.</p></article>
<article class="card reveal"><span class="n">04</span><span class="icb b-green">{ic("handshake")}</span><h3>Start receiving referrals</h3><p>Once onboarded, you begin receiving client introductions from our portfolio companies, plus access to the content platform and investment opportunities.</p></article>
</div>
</div></section>

<section class="sec" id="content-visibility"><div class="wrap">
<div class="sec-head c"><p class="eyebrow">Content and visibility</p><h2>Guest articles, <em>with your name on them</em></h2>
<p class="muted">Strategic Partners can contribute guest articles. With your agreement, we share them across our LinkedIn, Instagram and X, and feature selected pieces on this website. Published with full author attribution. Free for all Strategic Partners.</p></div>
<div class="grid g3">
<article class="card reveal"><span class="icb b-navy">{ic("file")}</span><h3>Guest articles</h3><p>Industry insights, sector trends, case studies, how-to guides for business owners, and thought-leadership pieces.</p></article>
<article class="card reveal"><span class="icb b-teal">{ic("globe")}</span><h3>Shared on our channels</h3><p>Partner content is shared across SAAR Holdings’ LinkedIn, Instagram and X, giving your expertise additional reach.</p></article>
<article class="card reveal"><span class="icb b-amber">{ic("eye")}</span><h3>Featured on the website</h3><p>Selected pieces are featured on the SAAR Holdings website, published with full author attribution.</p></article>
</div>
<div class="cta-row" style="justify-content:center"><a class="btn" href="{PARTNER_ENQ}">Join the partner network {ic("arrow","ic ic-sm")}</a></div>
</div></section>

{''.join(way_dialog(w) for w in WAYS)}
'''

# ---------------- BOARD ----------------
board_body = f'''
<section class="phero">{mesh()}<div class="wrap">
<p class="eyebrow anim">Board &amp; leadership</p><h1 class="anim d1">The people <em>behind SAAR</em></h1>
<p class="lede anim d2">Two founders, one plan: build great UK businesses and hold them for the long term.</p>
</div></section>
<section class="sec"><div class="wrap">
<article class="card leader reveal" id="harish">
<div class="pic"><picture><source srcset="assets/img/harish-600.webp" type="image/webp"><img src="assets/img/harish-600.jpg" alt="Harish Manderna, Founder and Director of SAAR Holdings Ltd" width="600" height="829" loading="lazy"></picture></div>
<div class="body"><p class="role">Founder &amp; Director</p><h2>Mr Harish Manderna</h2>
<p class="muted">Harish leads finance and strategy at SAAR. He identifies and evaluates acquisition targets, runs commercial due diligence, structures deals and builds the models behind every decision, then negotiates the terms and manages our advisers.</p>
<p class="muted">His foundation was built at sea: nearly three years as a Trainee Navigating Officer on chemical tankers, gas carriers and bulk carriers, which gives him a practical edge in contracts, liability and commercial risk. He holds an LLM in International Maritime Law (Distinction) from the University of Strathclyde.</p>
<div class="chips"><span class="chip">{ic("search")}M&amp;A and deal sourcing</span><span class="chip">{ic("chart")}Financial modelling</span><span class="chip">{ic("shield")}Due diligence</span><span class="chip">{ic("scale")}Contract negotiation</span></div>
<div class="cta-row" style="margin-top:12px"><a class="btn btn-sm" href="https://harishmanderna.com" rel="noopener">Visit harishmanderna.com {ic("arrow","ic ic-sm")}</a><a class="btn btn-sm btn-ghost" href="https://www.linkedin.com/in/harishmanderna" target="_blank" rel="noopener">LinkedIn</a></div>
</div></article>
<article class="card leader reveal" id="asif">
<div class="pic" id="asif-pic"><picture><source srcset="assets/img/asif-raza-v3.webp" type="image/webp"><img class="asif-photo" src="assets/img/asif-raza-v3.jpg" alt="Asif Raza, Director &amp; Co-Founder, SAAR Holdings" width="1144" height="1380" loading="lazy"></picture></div>
<div class="body"><p class="role">Director &amp; Co-founder</p><h2>Mr Asif Raza</h2>
<p class="muted">Asif co-founded SAAR and leads day-to-day operations across the group. He oversees store operations, supplier and franchise relationships, and the teams that run our businesses on the ground.</p>
<div class="chips"><span class="chip">{ic("store")}Retail operations</span><span class="chip">{ic("users")}Team leadership</span><span class="chip">{ic("handshake")}Partner relationships</span></div>
<div class="cta-row" style="margin-top:12px"><a class="btn btn-sm btn-ghost" href="https://www.linkedin.com/in/asif-raza-291035102" target="_blank" rel="noopener">LinkedIn</a></div>
</div></article>
</div></section>
{band('Speak to a director','Both directors read every enquiry.','enquiry.html','Make an enquiry')}
'''

# ---------------- ENQUIRY ----------------
COMP = [('SAAR Holdings Ltd','Acquisitions, management and partnerships'),('SAAR Convenience Store Ltd','Convenience retail and Morrisons Daily stores'),('DENPAD Ltd','E-commerce and online retail')]
PURP = ['Operational Management','Strategic Acquisition / sell my business','Partnership','Investment','Other']
enq_body = f'''
<section class="phero">{mesh()}<div class="wrap">
<p class="eyebrow anim">Enquiry</p><h1 class="anim d1">Let's <em>talk</em></h1>
<p class="lede anim d2">Three quick steps. Free, no obligation. A director replies within one working day.</p>
</div></section>
<section class="sec"><div class="wrap enq">
<aside class="card contact-card reveal" id="contact"><h3>Contact the directors</h3><p>Prefer email or a call? Reach us any day.</p>
<ul class="cl">
<li>{ic("mail")}<div><small>Directors</small><a href="mailto:director@saarholdings.co.uk">director@saarholdings.co.uk</a></div></li>
<li>{ic("mail")}<div><small>Operations</small><a href="mailto:operations@saarholdings.co.uk">operations@saarholdings.co.uk</a></div></li>
<li>{ic("phone")}<div><small>Phone</small><a href="tel:+447359574175">+44 7359 574175</a></div></li>
<li>{ic("clock")}<div><small>Hours</small>We reply within one working day.</div></li>
<li>{ic("pin")}<div><small>Address</small>Based in Glasgow, registered in Scotland</div></li>
</ul></aside>
<div class="card form-card reveal">
<ol class="progress" aria-label="Progress"><li class="on">1. Company</li><li>2. Your details</li><li>3. Review</li></ol>
<form id="enquiry" method="post" action="https://os.saarholdings.co.uk/api/public/enquiry" novalidate>
<input type="text" name="_honey" tabindex="-1" autocomplete="off" style="display:none" aria-hidden="true">
<div data-step="1"><h3 style="margin-bottom:14px">Which company is your enquiry for?</h3>
<div class="tiles">{''.join(f'<label class="tile"><input type="radio" name="organisation" value="{n}"{" checked" if i==0 else ""}><span class="in"><span class="icb {["b-navy","b-red","b-violet"][i]}" style="width:42px;height:42px">{ic(["building","store","cart"][i])}</span><b>{n}</b><span>{d}</span></span></label>' for i,(n,d) in enumerate(COMP))}</div>
<p class="err" id="e-company" style="color:#A33A2B;font-size:.82rem;margin-top:8px"></p>
<div class="step-actions"><span></span><button type="button" class="btn" data-go="2">Continue {ic("arrow","ic ic-sm")}</button></div></div>
<div data-step="2" hidden><h3 style="margin-bottom:14px">Your details</h3>
<div class="fields">
<div class="fld" data-f="name"><label for="name">Full name</label><input id="name" name="name" autocomplete="name" required><span class="err"></span></div>
<div class="fld" data-f="email"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required><span class="err"></span></div>
<div class="fld" data-f="phone"><label for="phone">Phone <span class="muted" style="font-weight:400">(optional)</span></label><input id="phone" name="phone" type="tel" autocomplete="tel" placeholder="Optional"><span class="err"></span></div>
<div class="fld" data-f="purpose"><label for="purpose">Purpose</label><select id="purpose" name="purpose" required><option value="">Choose one</option>{''.join(f'<option>{p}</option>' for p in PURP)}</select><span class="err"></span></div>
<div class="fld full" data-f="message"><label for="message">Message</label><textarea id="message" name="message" required placeholder="Tell us briefly about your business, deal or idea."></textarea><p class="msg-hint" id="msg-hint" hidden></p><span class="err"></span></div>
</div>
<div class="step-actions"><button type="button" class="btn btn-ghost" data-go="1">Back</button><button type="button" class="btn" data-go="3">Review {ic("arrow","ic ic-sm")}</button></div></div>
<div data-step="3" hidden><h3 style="margin-bottom:14px">Review and submit</h3><dl class="review"></dl>
<p class="notice">By submitting, you agree that SAAR Holdings Ltd may contact you about this enquiry. You will receive a confirmation email.</p>
<div class="form-error" hidden></div>
<div class="step-actions"><button type="button" class="btn btn-ghost" data-go="2">Edit</button><button type="submit" class="btn">Submit enquiry</button></div></div>
<div data-step="4" hidden><div class="thanks"><div class="tick"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg></div><h2>Thank you</h2><p class="muted">Your enquiry has been received and a confirmation email has been sent. A director will reply within one working day.</p><div class="cta-row" style="justify-content:center"><a class="btn btn-ghost" href="index.html">Back to home</a></div></div></div>
</form>
<p class="form-legal">The SAAR Holdings team and directors read every enquiry. We reply within one working day. See our <a href="privacy.html">Privacy Notice</a>.</p>
</div>
</div></section>
'''

nf_body = f'''<section class="phero">{mesh()}<div class="wrap"><p class="eyebrow">404</p><h1>Page <em>not found</em></h1><p class="lede">The page you are looking for has moved. Try one of these instead.</p><div class="cta-row"><a class="btn" href="index.html">Home</a><a class="btn btn-ghost" href="pathways.html">Sell Your Business</a><a class="btn btn-ghost" href="enquiry.html">Enquiry</a></div></div></section>'''

priv_body = f'''
<section class="phero">{mesh()}<div class="wrap">
<p class="eyebrow anim">Privacy</p><h1 class="anim d1">Privacy <em>Notice</em></h1>
<p class="lede anim d2">How SAAR Holdings Ltd collects, uses and looks after enquiry data. Based in Glasgow, registered in Scotland.</p>
</div></section>
<section class="sec"><div class="wrap legal">
<article class="card reveal">
<h2>Who is responsible</h2>
<p>The data controller is SAAR Holdings Ltd, a company registered in Scotland (company number SC878352) and based in Glasgow.</p>
<h2>Confidentiality &amp; Non-Disclosure Agreement (NDA)</h2>
<p>We treat every business sale and operational management enquiry in strict confidence. Before any detailed review, document exchange or substantive discussions take place, SAAR Holdings Ltd will sign a formal Non-Disclosure Agreement (NDA) with you. No information, financial details or documents you share will ever be disclosed outside SAAR Holdings without your explicit written permission.</p>
<h2>UK Data Protection Act &amp; UK GDPR compliance</h2>
<p>SAAR Holdings Ltd handles all personal and business information strictly in accordance with the UK Data Protection Act 2018 and UK GDPR. Your data and any optional documents or photos you choose to upload are stored privately inside our encrypted internal system (never on public URLs) and are accessible only to authorised SAAR directors.</p>
<h2>What we collect</h2>
<p>When you submit an enquiry or intake form through this website, we collect your contact details (name, email address, phone number and preferred contact time), the business information you provide, your consent timestamp, and any optional documents, photos or notes you choose to attach. You never have to upload documents upfront — you are welcome to leave a note and share them only after an NDA is signed or when we speak.</p>
<h2>Visitor analytics</h2>
<p>This website uses a cookieless SAAR OS visitor analytics beacon (<a href="https://os.saarholdings.co.uk/api/analytics/beacon.js">os.saarholdings.co.uk/api/analytics/beacon.js</a>). It records page views, time on page, and whether an enquiry or intake form was started or left unfinished. The beacon sets no cookies. SAAR Holdings Ltd holds this data on its own server. We rely on legitimate interests to understand how the site is used and to improve it. Questions: <a href="mailto:director@saarholdings.co.uk">director@saarholdings.co.uk</a>.</p>
<h2>How we use it</h2>
<p>We use enquiry data solely to read and respond to enquiries, evaluate potential business acquisitions, operational management mandates or partnerships, and manage follow-up discussions. We do not sell this information, share it with third parties, or use it for unrelated marketing.</p>
<h2>How long we keep it</h2>
<p>We keep enquiry data only as long as needed to handle the enquiry and any resulting discussions. If an enquiry does not progress, we keep it for up to 24 months, unless the law requires us to keep it longer.</p>
<h2>Your rights</h2>
<p>Under UK GDPR you can ask to access, correct or delete your personal data, or ask a question about how we use it. Contact <a href="mailto:operations@saarholdings.co.uk">operations@saarholdings.co.uk</a>. You can also complain to the Information Commissioner’s Office (ICO) if you are unhappy with how we have handled your data.</p>
<h2>Contact</h2>
<p>SAAR Holdings Ltd, based in Glasgow, registered in Scotland, company number SC878352. Email <a href="mailto:operations@saarholdings.co.uk">operations@saarholdings.co.uk</a>.</p>
</article>
</div></section>
'''


# ---------------- SELL & OPERATIONAL MANAGEMENT INTAKE FORMS ----------------
INTAKE_SECTORS = [
    'Convenience store / Newsagent / Off-licence',
    'Hospitality / Café / Restaurant / Takeaway',
    'Retail / High street shop',
    'E-commerce / Online retail',
    'Logistics / Haulage / Transport',
    'Trades / Construction / Property services',
    'Care / Healthcare / Pharmacy',
    'Manufacturing / Wholesale',
    'Professional / B2B services',
    'Other',
]
TURNOVER_BANDS = [
    'Under £100k',
    '£100k – £250k',
    '£250k – £500k',
    '£500k – £1m',
    '£1m – £2.5m',
    '£2.5m – £5m',
    '£5m+',
    'Prefer not to say yet',
]
EBITDA_BANDS = [
    'Break-even / Loss-making',
    'Under £50k',
    '£50k – £100k',
    '£100k – £250k',
    '£250k – £500k',
    '£500k+',
    'Prefer not to say yet',
]
SELL_REASONS = [
    'Retirement',
    'Health or family reasons',
    'Moving on to a new venture',
    'Relocation',
    'Looking to step back from day-to-day running',
    'Financial / restructuring',
    'Other',
]
MGMT_TIMELINES = [
    'Immediately (within 30 days)',
    '1 – 3 months',
    '3 – 6 months',
    '6+ months / Exploring options',
]
TRUST_STRIP = '''<div class="trust-strip" role="note" aria-label="Confidentiality guarantee">
<span><i class="dot" aria-hidden="true"></i>100% confidential</span>
<span><i class="dot" aria-hidden="true"></i>NDA signed before detailed discussions</span>
<span><i class="dot" aria-hidden="true"></i>UK Data Protection Act compliant</span>
<span><i class="dot" aria-hidden="true"></i>Direct to SAAR directors</span>
</div>'''

def _step3_and_success(form_id, prefix_example):
    return f'''<div data-step="3" class="intake-step" hidden>
<div class="step-head">
<h2>Documents &amp; photos <span class="opt-tag">(optional)</span></h2>
<p>You can attach accounts, a lease, or photos of the premises now — or skip this step and share them once an NDA is signed.</p>
</div>
<div class="fields">
<div class="fld full">
<label for="{form_id}-files">Upload files <span class="opt-tag">(optional · images, PDF, Word, Excel · max 25 MB each)</span></label>
<div class="dropzone" data-dropzone>
<input id="{form_id}-files" name="files" type="file" multiple accept=".jpg,.jpeg,.png,.webp,.heic,.heif,.pdf,.doc,.docx,.xls,.xlsx,.csv,image/*">
<span class="dropzone-icon" aria-hidden="true"><svg class="ic" viewBox="0 0 24 24"><path d="M12 16V4"/><path d="m7 9 5-5 5 5"/><path d="M4 16v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"/></svg></span>
<strong>Tap to choose files or drag and drop here</strong>
<small>Accounts, lease, premises photos, or other documents. Stored privately — never on public links.</small>
</div>
<span class="err" data-file-error role="alert"></span>
<ul class="file-list" data-file-list></ul>
</div>
<div class="fld full" data-f="documentNotes">
<label for="{form_id}-docnotes">Document notes or preferences <span class="opt-tag">(optional)</span></label>
<textarea id="{form_id}-docnotes" name="documentNotes" placeholder="e.g. Happy to share accounts and lease once an NDA is signed, or discuss on our call."></textarea>
<span class="err"></span>
</div>
<div class="fld full" data-f="consent">
<label class="inline-check">
<input type="checkbox" name="consent" value="true" required>
<span>I agree that SAAR Holdings Ltd may review this enquiry and contact me in strict confidence in accordance with the <a href="privacy.html" target="_blank" rel="noopener">Privacy Notice</a> (UK Data Protection Act / UK GDPR).<span class="req-star" aria-hidden="true">*</span></span>
</label>
<span class="err"></span>
</div>
</div>
<div class="intake-banner-err" data-form-error hidden role="alert"></div>
<div class="step-actions">
<button type="button" class="btn btn-ghost" data-go="2">Back</button>
<button type="submit" class="btn">Submit confidential enquiry {ic("arrow","ic ic-sm")}</button>
</div>
</div>
<div data-step="4" class="intake-step" hidden>
<div class="thanks">
<div class="tick"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg></div>
<h2>Enquiry received</h2>
<p class="muted">Thank you — your details are safely with the SAAR Holdings directors.</p>
<div class="ref-box">
<small>Reference number</small>
<strong data-ref-code>{prefix_example}</strong>
</div>
<div><button type="button" class="btn btn-ghost btn-sm" data-copy-ref>Copy reference</button></div>
<ul class="next-steps">
<li>We have emailed your confirmation and reference number from <strong>director@saarholdings.co.uk</strong>.</li>
<li>A director will review your submission and reply within <strong>one working day</strong>.</li>
<li>We will put a formal <strong>Non-Disclosure Agreement (NDA)</strong> in place before any detailed review or document sharing.</li>
</ul>
<div class="cta-row" style="justify-content:center"><a class="btn btn-ghost" href="index.html">Back to home</a><a class="btn btn-ghost" href="pathways.html">Value Pathways</a></div>
</div>
</div>'''

_sec_opts = ''.join(f'<option value="{s}">{s}</option>' for s in INTAKE_SECTORS)
_to_opts = ''.join(f'<option value="{b}">{b}</option>' for b in TURNOVER_BANDS)
_eb_opts = ''.join(f'<option value="{b}">{b}</option>' for b in EBITDA_BANDS)
_sr_opts = ''.join(f'<option value="{r}">{r}</option>' for r in SELL_REASONS)
_tl_opts = ''.join(f'<option value="{t}">{t}</option>' for t in MGMT_TIMELINES)

INTAKE_HEAD = '''<link rel="stylesheet" href="assets/css/intake.css?v=5">
<script defer src="assets/js/intake.js?v=2"></script>
'''

sell_body = f'''
<section class="intake-hero">{mesh()}<div class="wrap">
<div class="intake-hero-top">
<p class="eyebrow">Strategic Acquisitions</p>
<a class="intake-switch" href="management.html">Looking for operational management instead? <strong>Switch form &rarr;</strong></a>
</div>
<h1>Sell Your <em>Business</em></h1>
<p class="lede">Clean, discreet acquisitions — usually completed in 30 to 90 days. Tell us a little about your business in three short steps.</p>
{TRUST_STRIP}
</div></section>
<section class="intake-sec"><div class="wrap intake-wrap">
<div class="card intake-card">
<ol class="intake-progress" aria-label="Form progress">
<li class="on">1. About you</li>
<li>2. Your business</li>
<li>3. Documents</li>
</ol>
<form id="sell-intake-form" data-intake-form="sell" data-track="sell-intake-form" method="post" action="https://os.saarholdings.co.uk/api/public/intake" enctype="multipart/form-data" novalidate>
<input type="text" name="_honey" tabindex="-1" autocomplete="off" style="display:none" aria-hidden="true">

<div data-step="1" class="intake-step">
<div class="step-head">
<h2>About you</h2>
<p>Direct to our directors — no brokers, no cold calls.</p>
</div>
<div class="fields">
<div class="fld" data-f="name">
<label for="sell-name">Full name<span class="req-star">*</span></label>
<input id="sell-name" name="name" autocomplete="name" required placeholder="Your full name">
<span class="err"></span>
</div>
<div class="fld" data-f="phone">
<label for="sell-phone">Phone number<span class="req-star">*</span></label>
<input id="sell-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required placeholder="e.g. 07700 900123">
<span class="err"></span>
</div>
<div class="fld" data-f="email">
<label for="sell-email">Email address<span class="req-star">*</span></label>
<input id="sell-email" name="email" type="email" inputmode="email" autocomplete="email" required placeholder="you@example.com">
<span class="err"></span>
</div>
<div class="fld" data-f="bestTime">
<label for="sell-time">Best time to contact <span class="opt-tag">(optional)</span></label>
<input id="sell-time" name="bestTime" placeholder="e.g. Weekday mornings or after 6pm">
<span class="err"></span>
</div>
</div>
<div class="step-actions">
<span></span>
<button type="button" class="btn" data-go="2">Continue to business details {ic("arrow","ic ic-sm")}</button>
</div>
</div>

<div data-step="2" class="intake-step" hidden>
<div class="step-head">
<h2>Your business</h2>
<p>Rough figures are fine — we can verify details once an NDA is signed.</p>
</div>
<div class="fields">
<div class="fld" data-f="businessName">
<label for="sell-biz">Business name<span class="req-star">*</span></label>
<input id="sell-biz" name="businessName" required placeholder="Trading or company name">
<span class="err"></span>
</div>
<div class="fld" data-f="sector">
<label for="sell-sector">Business type / sector<span class="req-star">*</span></label>
<select id="sell-sector" name="sector" required><option value="">Select sector</option>{_sec_opts}</select>
<span class="err"></span>
</div>
<div class="fld full" data-f="sectorOther" data-cond-sector-other hidden>
<label for="sell-sector-other">Please specify your business type<span class="req-star">*</span></label>
<input id="sell-sector-other" name="sectorOther" placeholder="Describe your sector or trade">
<span class="err"></span>
</div>
<div class="fld" data-f="location">
<label for="sell-loc">Town / city &amp; postcode<span class="req-star">*</span></label>
<input id="sell-loc" name="location" required placeholder="e.g. Glasgow, G2 5TS">
<span class="err"></span>
</div>
<div class="fld" data-f="yearsTrading">
<label for="sell-years">Years trading <span class="opt-tag">(optional)</span></label>
<input id="sell-years" name="yearsTrading" type="text" inputmode="numeric" placeholder="e.g. 8">
<span class="err"></span>
</div>
<div class="fld" data-f="turnoverBand">
<label for="sell-turnover">Annual turnover <span class="opt-tag">(optional)</span></label>
<select id="sell-turnover" name="turnoverBand"><option value="">Select turnover band</option>{_to_opts}</select>
<span class="err"></span>
</div>
<div class="fld" data-f="ebitdaBand">
<label for="sell-ebitda">Annual profit / EBITDA <span class="opt-tag">(optional)</span></label>
<select id="sell-ebitda" name="ebitdaBand"><option value="">Select profit band</option>{_eb_opts}</select>
<span class="err"></span>
</div>
<div class="fld full" data-f="askingPrice">
<label for="sell-asking">Asking price (£) <span class="opt-tag">(optional)</span></label>
<input id="sell-asking" name="askingPrice" type="text" inputmode="decimal" placeholder="e.g. 150000">
<label class="inline-check compact"><input type="checkbox" name="askingNotSure" value="true"><span>Not sure yet — open to valuation / discussion</span></label>
<span class="err"></span>
</div>
<div class="fld full" data-f="tenure">
<label>Leasehold or Freehold<span class="req-star">*</span></label>
<div class="choice-grid">
<label class="choice-pill"><input type="radio" name="tenure" value="Leasehold"><span>Leasehold</span></label>
<label class="choice-pill"><input type="radio" name="tenure" value="Freehold"><span>Freehold</span></label>
</div>
<span class="err"></span>
</div>
<div class="cond-box" data-cond-leasehold hidden>
<div class="fld" data-f="leaseYears">
<label for="sell-lease-yrs">Lease years remaining <span class="opt-tag">(optional)</span></label>
<input id="sell-lease-yrs" name="leaseYears" type="text" inputmode="numeric" placeholder="e.g. 10">
<span class="err"></span>
</div>
<div class="fld" data-f="annualRent">
<label for="sell-rent">Annual rent (£) <span class="opt-tag">(optional)</span></label>
<input id="sell-rent" name="annualRent" type="text" inputmode="decimal" placeholder="e.g. 24000">
<span class="err"></span>
</div>
</div>
<div class="fld" data-f="staffCount">
<label for="sell-staff">Number of staff <span class="opt-tag">(optional)</span></label>
<input id="sell-staff" name="staffCount" type="text" inputmode="numeric" placeholder="e.g. 6">
<span class="err"></span>
</div>
<div class="fld" data-f="reason">
<label for="sell-reason">Reason for selling <span class="opt-tag">(optional)</span></label>
<select id="sell-reason" name="reason"><option value="">Select reason</option>{_sr_opts}</select>
<span class="err"></span>
</div>
<div class="fld full" data-f="reasonNotes">
<label for="sell-reason-notes">Anything else about the business or sale? <span class="opt-tag">(optional)</span></label>
<textarea id="sell-reason-notes" name="reasonNotes" placeholder="Key highlights, ideal timescale, or anything you would like us to know."></textarea>
<span class="err"></span>
</div>
</div>
<div class="step-actions">
<button type="button" class="btn btn-ghost" data-go="1">Back</button>
<button type="button" class="btn" data-go="3">Continue to documents {ic("arrow","ic ic-sm")}</button>
</div>
</div>

{_step3_and_success('sell', 'SAAR-SELL-2612-001')}
</form>
<div class="autosave-note">
<span data-autosave-status>No account required · Confidential submission</span>
<span><a href="privacy.html">Privacy Notice &amp; NDA policy</a></span>
</div>
</div>
</div></section>
'''

mgmt_body = f'''
<section class="intake-hero">{mesh()}<div class="wrap">
<div class="intake-hero-top">
<p class="eyebrow">Operational Management</p>
<a class="intake-switch" href="sell.html">Looking to sell your business instead? <strong>Switch form &rarr;</strong></a>
</div>
<h1>Operational <em>Management</em></h1>
<p class="lede">Keep ownership of your business while SAAR runs day-to-day operations, staff, systems and accounts. Tell us what you need in three short steps.</p>
{TRUST_STRIP}
</div></section>
<section class="intake-sec"><div class="wrap intake-wrap">
<div class="card intake-card">
<ol class="intake-progress" aria-label="Form progress">
<li class="on">1. About you</li>
<li>2. Your business</li>
<li>3. Documents</li>
</ol>
<form id="management-intake-form" data-intake-form="management" data-track="management-intake-form" method="post" action="https://os.saarholdings.co.uk/api/public/intake" enctype="multipart/form-data" novalidate>
<input type="text" name="_honey" tabindex="-1" autocomplete="off" style="display:none" aria-hidden="true">

<div data-step="1" class="intake-step">
<div class="step-head">
<h2>About you</h2>
<p>Direct to our directors — we reply within one working day.</p>
</div>
<div class="fields">
<div class="fld" data-f="name">
<label for="mgmt-name">Full name<span class="req-star">*</span></label>
<input id="mgmt-name" name="name" autocomplete="name" required placeholder="Your full name">
<span class="err"></span>
</div>
<div class="fld" data-f="phone">
<label for="mgmt-phone">Phone number<span class="req-star">*</span></label>
<input id="mgmt-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required placeholder="e.g. 07700 900123">
<span class="err"></span>
</div>
<div class="fld" data-f="email">
<label for="mgmt-email">Email address<span class="req-star">*</span></label>
<input id="mgmt-email" name="email" type="email" inputmode="email" autocomplete="email" required placeholder="you@example.com">
<span class="err"></span>
</div>
<div class="fld" data-f="bestTime">
<label for="mgmt-time">Best time to contact <span class="opt-tag">(optional)</span></label>
<input id="mgmt-time" name="bestTime" placeholder="e.g. Weekday afternoons">
<span class="err"></span>
</div>
</div>
<div class="step-actions">
<span></span>
<button type="button" class="btn" data-go="2">Continue to business details {ic("arrow","ic ic-sm")}</button>
</div>
</div>

<div data-step="2" class="intake-step" hidden>
<div class="step-head">
<h2>Your business &amp; handover goals</h2>
<p>Tell us how the business runs today and what support you want from SAAR.</p>
</div>
<div class="fields">
<div class="fld" data-f="businessName">
<label for="mgmt-biz">Business name<span class="req-star">*</span></label>
<input id="mgmt-biz" name="businessName" required placeholder="Trading or company name">
<span class="err"></span>
</div>
<div class="fld" data-f="sector">
<label for="mgmt-sector">Business type / sector<span class="req-star">*</span></label>
<select id="mgmt-sector" name="sector" required><option value="">Select sector</option>{_sec_opts}</select>
<span class="err"></span>
</div>
<div class="fld full" data-f="sectorOther" data-cond-sector-other hidden>
<label for="mgmt-sector-other">Please specify your business type<span class="req-star">*</span></label>
<input id="mgmt-sector-other" name="sectorOther" placeholder="Describe your sector or trade">
<span class="err"></span>
</div>
<div class="fld" data-f="location">
<label for="mgmt-loc">Town / city &amp; postcode<span class="req-star">*</span></label>
<input id="mgmt-loc" name="location" required placeholder="e.g. Edinburgh, EH1 3DG">
<span class="err"></span>
</div>
<div class="fld" data-f="yearsTrading">
<label for="mgmt-years">Years trading <span class="opt-tag">(optional)</span></label>
<input id="mgmt-years" name="yearsTrading" type="text" inputmode="numeric" placeholder="e.g. 5">
<span class="err"></span>
</div>
<div class="fld" data-f="turnoverBand">
<label for="mgmt-turnover">Annual turnover <span class="opt-tag">(optional)</span></label>
<select id="mgmt-turnover" name="turnoverBand"><option value="">Select turnover band</option>{_to_opts}</select>
<span class="err"></span>
</div>
<div class="fld" data-f="staffCount">
<label for="mgmt-staff">Number of staff <span class="opt-tag">(optional)</span></label>
<input id="mgmt-staff" name="staffCount" type="text" inputmode="numeric" placeholder="e.g. 8">
<span class="err"></span>
</div>
<div class="fld full" data-f="tenure">
<label>Leasehold or Freehold <span class="opt-tag">(optional)</span></label>
<div class="choice-grid">
<label class="choice-pill"><input type="radio" name="tenure" value="Leasehold"><span>Leasehold</span></label>
<label class="choice-pill"><input type="radio" name="tenure" value="Freehold"><span>Freehold</span></label>
</div>
<span class="err"></span>
</div>
<div class="fld full" data-f="currentManagement">
<label>Current management <span class="opt-tag">(optional)</span></label>
<div class="choice-grid">
<label class="choice-pill"><input type="radio" name="currentManagement" value="Owner-run"><span>Owner-run</span></label>
<label class="choice-pill"><input type="radio" name="currentManagement" value="Manager-run"><span>Manager-run</span></label>
<label class="choice-pill"><input type="radio" name="currentManagement" value="Staff-run"><span>Staff-run</span></label>
</div>
<span class="err"></span>
</div>
<div class="fld full" data-f="supportWanted">
<label>What support do you want from SAAR? <span class="opt-tag">(optional · select all that apply)</span></label>
<div class="choice-grid">
<label class="choice-pill"><input type="checkbox" name="supportWanted" value="Operations"><span>Operations</span></label>
<label class="choice-pill"><input type="checkbox" name="supportWanted" value="Management takeover"><span>Management takeover</span></label>
<label class="choice-pill"><input type="checkbox" name="supportWanted" value="Turnaround"><span>Turnaround</span></label>
<label class="choice-pill"><input type="checkbox" name="supportWanted" value="Other"><span>Other</span></label>
</div>
<input id="mgmt-support-notes" name="supportNotes" style="margin-top:8px" placeholder="Optional note on the support you are looking for">
<span class="err"></span>
</div>
<div class="fld" data-f="timeline">
<label for="mgmt-timeline">Preferred timeline<span class="req-star">*</span></label>
<select id="mgmt-timeline" name="timeline" required><option value="">Select timeline</option>{_tl_opts}</select>
<span class="err"></span>
</div>
<div class="fld" data-f="stayInvolved">
<label>Do you want to stay involved? <span class="opt-tag">(optional)</span></label>
<div class="choice-grid">
<label class="choice-pill"><input type="radio" name="stayInvolved" value="Yes"><span>Yes</span></label>
<label class="choice-pill"><input type="radio" name="stayInvolved" value="Partly"><span>Partly</span></label>
<label class="choice-pill"><input type="radio" name="stayInvolved" value="No"><span>No</span></label>
</div>
<span class="err"></span>
</div>
<div class="fld full" data-f="stayInvolvedNotes">
<label for="mgmt-involved-notes">Involvement notes <span class="opt-tag">(optional)</span></label>
<input id="mgmt-involved-notes" name="stayInvolvedNotes" placeholder="e.g. Monthly reporting call only, or hands-off completely">
<span class="err"></span>
</div>
<div class="fld full" data-f="reason">
<label for="mgmt-reason">Reason for handing over operations <span class="opt-tag">(optional)</span></label>
<textarea id="mgmt-reason" name="reason" placeholder="Tell us what is prompting the handover and what a great outcome looks like for you."></textarea>
<span class="err"></span>
</div>
</div>
<div class="step-actions">
<button type="button" class="btn btn-ghost" data-go="1">Back</button>
<button type="button" class="btn" data-go="3">Continue to documents {ic("arrow","ic ic-sm")}</button>
</div>
</div>

{_step3_and_success('mgmt', 'SAAR-OPS-2612-001')}
</form>
<div class="autosave-note">
<span data-autosave-status>No account required · Confidential submission</span>
<span><a href="privacy.html">Privacy Notice &amp; NDA policy</a></span>
</div>
</div>
</div></section>
'''

PAGES = [
 ('index.html','SAAR Holdings Ltd | We build. We hold. We grow. | Glasgow','SAAR Holdings Ltd is based in Glasgow, registered in Scotland, and acquires, operates and grows UK businesses across retail, food, e-commerce and more.',home_body,home_ld),
 ('pathways.html','Value Pathways: Operational Management & Acquisitions | SAAR Holdings','Keep your business and let SAAR run it under a Management Services Agreement, or sell it through a clean 30 to 90 day acquisition. SAAR Holdings Ltd is based in Glasgow, registered in Scotland.',path_body,''),
 ('sell.html','Sell Your Business | Strategic Acquisitions | SAAR Holdings Ltd','Sell your UK business cleanly and confidentially to SAAR Holdings Ltd. NDA signed before detailed discussions. Reply within one working day.',sell_body,INTAKE_HEAD),
 ('management.html','Operational Management | Hand Over Operations | SAAR Holdings Ltd','Keep ownership of your UK business while SAAR Holdings Ltd manages day-to-day operations, staff, systems and accounts. NDA signed before detailed discussions.',mgmt_body,INTAKE_HEAD),
 ('holdings.html','Holdings: A Portfolio Built to Compound | SAAR Holdings','SAAR Convenience Store Ltd, DENPAD Ltd, SAAR Intelligence, Wrap Republic, Morning Crumbs and the SAAR pipeline. SAAR Holdings Ltd is based in Glasgow, registered in Scotland.',hold_body,''),
 ('partners.html','Partner Network | SAAR Holdings Ltd','Law firms, accountants, finance providers, healthcare professionals, industry specialists and consultants who work with SAAR Holdings. Based in Glasgow, registered in Scotland.',part_body,''),
 ('board.html','Board & Leadership | SAAR Holdings Ltd','Meet the directors of SAAR Holdings Ltd: Harish Manderna, Founder and Director, and Asif Raza, Director and Co-founder. Based in Glasgow, registered in Scotland.',board_body,''),
 ('enquiry.html','Enquiry | Contact SAAR Holdings Ltd, Glasgow','Contact SAAR Holdings Ltd about operational management, selling your business, partnerships or investment. Free, three quick steps. Based in Glasgow, registered in Scotland.',enq_body,''),
 ('privacy.html','Privacy Notice | SAAR Holdings Ltd','How SAAR Holdings Ltd, based in Glasgow and registered in Scotland, collects and uses enquiry data.',priv_body,''),
 ('404.html','Page not found | SAAR Holdings Ltd','This page could not be found.',nf_body,'<meta name="robots" content="noindex">\n'),
]
for f,t,d,b,x in PAGES:
    t = t.replace('&','&amp;')
    h = page(f,t,d,b,x, body_class='intake-page' if f in ('sell.html','management.html') else '')
    if f == '404.html':  # served for any missing path (e.g. /a/b/c), so make assets and links absolute
        h = h.replace('<head>','<head>\n<base href="/">',1).replace('<a class="skip" href="#main">Skip to content</a>','')
    open(os.path.join(OUT,f),'w').write(h)
# redirects for old URLs (treasury intentionally removed)
REDIR = {'people.html':'board.html','contact.html':'enquiry.html','operations.html':'pathways.html#operational','acquisitions.html':'pathways.html#acquisitions','services.html':'pathways.html'}
for o,n in REDIR.items():
    open(os.path.join(OUT,o),'w').write(f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>Moved | SAAR Holdings Ltd</title><meta name="robots" content="noindex"><link rel="canonical" href="{SITE}/{n.split("#")[0]}"><meta http-equiv="refresh" content="0;url={n}"><script defer src="https://os.saarholdings.co.uk/api/analytics/beacon.js" data-site="saarholdings.co.uk"></script></head><body><p>This page has moved: <a href="{n}">{n}</a></p></body></html>\n')
open(os.path.join(OUT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{SITE}/{"" if f=="index.html" else f}</loc><lastmod>2026-12-23</lastmod></url>\n' for f,*_ in PAGES if f!='404.html')+'</urlset>\n')
open(os.path.join(OUT,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
print('built')
