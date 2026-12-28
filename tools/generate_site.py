#!/usr/bin/env python3
"""
Generates all 10 static HTML pages for Ducofex Industries in shared/web/website_v1/Option1/
with unified Apple-inspired industrial layout, bilingual EN/TR attributes, complete SEO tags,
valid JSON-LD structured data, accessible markup, and data-edit-id hooks for the PHP Admin Panel.
"""

from __future__ import annotations
import html
import json
from pathlib import Path

OUT_DIR = Path("shared/web/website_v1/Option1")
SITE_URL = "https://ducofex.com"
OG_IMAGE = f"{SITE_URL}/images/brand/og-share.png"
LOGO_ABS = f"{SITE_URL}/images/brand/ducofex-transparent.png"

NAV_ITEMS = [
    ("index.html", "/", "Home", "Ana Sayfa", False),
    ("machines.html", "machines.html", "Machines", "Makineler", False),
    ("printing-3d.html", "printing-3d.html", "3D Printing", "3D Baskı", False),
    ("printable-models.html", "printable-models.html", "Printable Models", "Basılabilir Modeller", False),
    ("partners.html", "partners.html", "Partners", "İş Ortaklıkları", False),
    ("about-us.html", "about-us.html", "About", "Hakkımızda", False),
    ("contact-us.html", "contact-us.html", "Contact", "İletişim", False),
    ("lokumai.html", "lokumai.html", "LokumAI", "LokumAI", True),
]


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def t_attrs(en: str, tr: str, edit_id: str | None = None) -> str:
    parts = []
    if edit_id:
        parts.append(f'data-edit-id="{esc(edit_id)}"')
    parts.append(f'data-i18n-en="{esc(en)}"')
    parts.append(f'data-i18n-tr="{esc(tr)}"')
    return " ".join(parts)


def t_tag(tag: str, en: str, tr: str, cls: str = "", edit_id: str | None = None, extra: str = "") -> str:
    c_attr = f' class="{cls}"' if cls else ""
    e_attr = f" {extra}" if extra else ""
    return f"<{tag}{c_attr}{e_attr} {t_attrs(en, tr, edit_id)}>{esc(en)}</{tag}>"


def render_head(
    filename: str,
    canonical_path: str,
    title_en: str,
    title_tr: str,
    desc_en: str,
    desc_tr: str,
    og_type: str,
    json_ld_blocks: list[dict],
) -> str:
    assert 50 <= len(title_en) <= 60, f"{filename} EN title length {len(title_en)} out of 50..60"
    assert 50 <= len(title_tr) <= 60, f"{filename} TR title length {len(title_tr)} out of 50..60"
    assert 130 <= len(desc_en) <= 155, f"{filename} EN desc length {len(desc_en)} out of 130..155"
    assert 130 <= len(desc_tr) <= 155, f"{filename} TR desc length {len(desc_tr)} out of 130..155"

    canonical_url = f"{SITE_URL}{canonical_path}"
    ld_scripts = "\n".join(
        f'<script type="application/ld+json">\n{json.dumps(block, ensure_ascii=False, indent=2)}\n</script>'
        for block in json_ld_blocks
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark light">
<script>
(function(){{try{{var t=localStorage.getItem("ducofex-theme");if(t==="light"){{document.documentElement.classList.add("light-theme");document.documentElement.setAttribute("data-theme","light");document.querySelector('meta[name="color-scheme"]').setAttribute("content","light");}}else{{document.documentElement.classList.add("dark-theme");document.documentElement.setAttribute("data-theme","dark");}}}}catch(e){{}}}})();
</script>
<title {t_attrs(title_en, title_tr, "seo.title")}>{esc(title_en)}</title>
<meta name="description" {t_attrs(desc_en, desc_tr, "seo.description")} content="{esc(desc_en)}">
<link rel="canonical" href="{esc(canonical_url)}">

<!-- Open Graph -->
<meta property="og:type" content="{esc(og_type)}">
<meta property="og:site_name" content="Ducofex Industries">
<meta property="og:title" content="{esc(title_en)}">
<meta property="og:description" content="{esc(desc_en)}">
<meta property="og:url" content="{esc(canonical_url)}">
<meta property="og:image" content="{esc(OG_IMAGE)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Ducofex Industries — CNC Systems and Polymathic Engineering">

<!-- Twitter Card -->
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title_en)}">
<meta name="twitter:description" content="{esc(desc_en)}">
<meta name="twitter:image" content="{esc(OG_IMAGE)}">
<meta name="twitter:image:alt" content="Ducofex Industries — CNC Systems and Polymathic Engineering">

<!-- Icons & Styles -->
<link rel="icon" type="image/png" sizes="32x32" href="images/brand/favicon-32.png">
<link rel="apple-touch-icon" sizes="180x180" href="images/brand/apple-touch-icon.png">
<link rel="stylesheet" href="css/ducofex-theme.css">

{ld_scripts}
</head>"""


def render_header(active_file: str) -> str:
    nav_lis = []
    for fname, href, label_en, label_tr, has_soon in NAV_ITEMS:
        is_current = fname == active_file
        aria = ' aria-current="page"' if is_current else ""
        if has_soon:
            inner = (
                f'<span {t_attrs(label_en, label_tr)}>{esc(label_en)}</span>'
                f' <span class="dfx-nav-badge" {t_attrs("Soon", "Yakında")}>Soon</span>'
            )
            nav_lis.append(f'<li><a href="{href}"{aria}>{inner}</a></li>')
        else:
            nav_lis.append(
                f'<li><a href="{href}"{aria} {t_attrs(label_en, label_tr)}>{esc(label_en)}</a></li>'
            )
    nav_html = "\n          ".join(nav_lis)

    return f"""<body>
<a href="#main-content" class="skip-link visually-hidden" {t_attrs("Skip to main content", "Ana içeriğe geç")}>Skip to main content</a>

<header class="dfx-header">
  <div class="dfx-container dfx-header-bar">
    <a class="dfx-brand" href="/" aria-label="Ducofex Industries Home">
      <img src="images/brand/ducofex-transparent.png" alt="Ducofex Industries" width="136" height="51">
    </a>

    <nav id="primary-nav" class="dfx-nav" aria-label="Primary">
      <ul class="dfx-nav-list">
          {nav_html}
      </ul>
    </nav>

    <div class="dfx-utilities">
      <div class="dfx-lang-switch" role="group" aria-label="Language selection">
        <button type="button" data-lang-toggle="en" class="is-active" aria-pressed="true">EN</button>
        <button type="button" data-lang-toggle="tr" aria-pressed="false">TR</button>
      </div>

      <button type="button" id="theme-toggle" class="dfx-icon-btn" aria-label="Toggle light or dark theme" data-i18n-aria-en="Toggle light or dark theme" data-i18n-aria-tr="Açık veya koyu temayı değiştir" aria-pressed="false">
        <svg class="dfx-icon-sun" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
          <circle cx="12" cy="12" r="4.5"></circle>
          <path d="M12 2v2.5M12 19.5V22M4.93 4.93l1.77 1.77M17.3 17.3l1.77 1.77M2 12h2.5M19.5 12H22M4.93 19.07l1.77-1.77M17.3 6.7l1.77-1.77"></path>
        </svg>
        <svg class="dfx-icon-moon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
          <path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8Z"></path>
        </svg>
      </button>

      <button type="button" id="mobile-menu-toggle" class="dfx-menu-toggle" aria-expanded="false" aria-controls="primary-nav" {t_attrs("Menu", "Menü")}>Menu</button>
    </div>
  </div>
</header>"""


def render_footer() -> str:
    return f"""<footer class="dfx-footer">
  <div class="dfx-container">
    <div class="dfx-footer-grid">
      <div class="dfx-footer-brand">
        <a href="/" aria-label="Ducofex Industries Home">
          <img src="images/brand/ducofex-transparent.png" alt="Ducofex Industries" width="132" height="50" loading="lazy" decoding="async">
        </a>
        <p {t_attrs("Polymathic R&D and manufacturing studio engineering rigid CNC platforms, tactical wildfire-response UAVs, offline cultural Edge AI, and cryptographic software in Istanbul.", "İstanbul merkezli; rijit CNC platformları, taktik yangınla mücadele İHA sistemleri, çevrimdışı kültürel Edge AI ve kriptografik yazılım geliştiren polimatik Ar-Ge ve imalat stüdyosu.", "global.footer_tagline")}>Polymathic R&amp;D and manufacturing studio engineering rigid CNC platforms, tactical wildfire-response UAVs, offline cultural Edge AI, and cryptographic software in Istanbul.</p>
      </div>

      <div>
        <span class="dfx-footer-heading" {t_attrs("CNC Platforms", "CNC Platformları")}>CNC Platforms</span>
        <ul class="dfx-footer-list" role="list">
          <li><a href="machines.html" {t_attrs("CNC Machine Catalog", "CNC Makine Kataloğu")}>CNC Machine Catalog</a></li>
          <li><a href="gen-1.html" {t_attrs("Gen-1 Workshop CNC", "Gen-1 Atölye CNC")}>Gen-1 Workshop CNC</a></li>
          <li><a href="gen-2.html" {t_attrs("Gen-2 Production CNC", "Gen-2 Üretim CNC")}>Gen-2 Production CNC</a></li>
          <li><a href="machines.html#machine-comparison" {t_attrs("Gen-1 vs. Gen-2 Comparison", "Gen-1 ve Gen-2 Karşılaştırma")}>Gen-1 vs. Gen-2 Comparison</a></li>
        </ul>
      </div>

      <div>
        <span class="dfx-footer-heading" {t_attrs("Ecosystem & R&D", "Ekosistem ve Ar-Ge")}>Ecosystem &amp; R&amp;D</span>
        <ul class="dfx-footer-list" role="list">
          <li><a href="printing-3d.html" {t_attrs("Industrial 3D Printing", "Endüstriyel 3D Baskı")}>Industrial 3D Printing</a></li>
          <li><a href="printable-models.html" {t_attrs("Printable 3D CAD Models", "Basılabilir 3D CAD Modeller")}>Printable 3D CAD Models</a></li>
          <li><a href="lokumai.html" {t_attrs("LokumAI Edge Kiosk", "LokumAI Uç Yapay Zekâ")}>LokumAI Edge Kiosk</a></li>
          <li><a href="about-us.html" {t_attrs("Vision, Aviation & Roadmap", "Vizyon, Havacılık ve Yol Haritası")}>Vision, Aviation &amp; Roadmap</a></li>
          <li><a href="partners.html" {t_attrs("Strategic Partnerships", "Stratejik İş Ortaklıkları")}>Strategic Partnerships</a></li>
        </ul>
      </div>

      <div>
        <span class="dfx-footer-heading" {t_attrs("Direct Channels", "Doğrudan İletişim")}>Direct Channels</span>
        <ul class="dfx-footer-list" role="list">
          <li><a href="mailto:info@ducofex.com" data-global-social="email">info@ducofex.com</a></li>
          <li><a href="https://www.instagram.com/ducofex" target="_blank" rel="noopener" data-global-social="instagram">Instagram (@ducofex)</a></li>
          <li><a href="https://www.youtube.com/@Ducofex" target="_blank" rel="noopener" data-global-social="youtube">YouTube (@Ducofex)</a></li>
          <li><a href="contact-us.html" {t_attrs("Quotes & Social Directory", "Teklif ve Sosyal Medya Dizini")}>Quotes &amp; Social Directory</a></li>
        </ul>
      </div>
    </div>

    <div class="dfx-footer-bottom">
      <span {t_attrs("© 2026 Ducofex Industries. Istanbul, Türkiye. All rights reserved.", "© 2026 Ducofex Industries. İstanbul, Türkiye. Tüm hakları saklıdır.")}>© 2026 Ducofex Industries. Istanbul, Türkiye. All rights reserved.</span>
      <span {t_attrs("Mechanical Engineering · Tactical Aviation · Edge Intelligence", "Mekanik Mühendislik · Taktik Havacılık · Uç Yapay Zekâ")}>Mechanical Engineering · Tactical Aviation · Edge Intelligence</span>
    </div>
  </div>
</footer>

<script src="js/vendor/anime.min.js" defer></script>
<script src="js/ducofex-i18n.js" defer></script>
<script src="js/ducofex-motion.js" defer></script>
</body>
</html>"""


def render_breadcrumbs(crumbs: list[tuple[str, str, str]]) -> str:
    """crumbs: list of (href_or_empty, label_en, label_tr)"""
    items = []
    for i, (href, en, tr) in enumerate(crumbs):
        is_last = i == len(crumbs) - 1
        if is_last or not href:
            items.append(f'<li><span aria-current="page" {t_attrs(en, tr)}>{esc(en)}</span></li>')
        else:
            items.append(f'<li><a href="{href}" {t_attrs(en, tr)}>{esc(en)}</a></li>')
    return f"""<nav class="dfx-breadcrumb" aria-label="Breadcrumb">
  <div class="dfx-container">
    <ol>
      {"".join(items)}
    </ol>
  </div>
</nav>"""


def make_breadcrumb_ld(crumbs: list[tuple[str, str]]) -> dict:
    """crumbs: list of (abs_url, name_en)"""
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": idx + 1,
                "name": name,
                "item": url,
            }
            for idx, (url, name) in enumerate(crumbs)
        ],
    }


def make_faq_section_and_ld(
    heading_en: str,
    heading_tr: str,
    intro_en: str,
    intro_tr: str,
    faqs: list[tuple[str, str, str, str, str]],
) -> tuple[str, dict]:
    """faqs: list of (id_key, q_en, q_tr, a_en, a_tr). Ensures verbatim JSON-LD match."""
    details_blocks = []
    ld_entities = []
    for key, q_en, q_tr, a_en, a_tr in faqs:
        details_blocks.append(
            f"""<details class="dfx-faq-item">
          <summary><span {t_attrs(q_en, q_tr, f"faq.{key}.q")}>{esc(q_en)}</span></summary>
          <div class="dfx-faq-answer">
            <p {t_attrs(a_en, a_tr, f"faq.{key}.a")}>{esc(a_en)}</p>
          </div>
        </details>"""
        )
        ld_entities.append(
            {
                "@type": "Question",
                "name": q_en,
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": a_en,
                },
            }
        )

    section_html = f"""<section class="dfx-section" id="faq">
  <div class="dfx-container dfx-split">
    <div class="dfx-split-sticky">
      <span class="dfx-eyebrow" {t_attrs("Buyer FAQ", "Sıkça Sorulan Sorular")}>Buyer FAQ</span>
      <h2 {t_attrs(heading_en, heading_tr, "faq.heading")}>{esc(heading_en)}</h2>
      <p class="dfx-split-intro" {t_attrs(intro_en, intro_tr, "faq.intro")}>{esc(intro_en)}</p>
    </div>
    <div class="dfx-faq-list" data-anime-group>
      {"".join(details_blocks)}
    </div>
  </div>
</section>"""

    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": ld_entities,
    }
    return section_html, faq_ld


def svg_cnc_schematic(label_code: str) -> str:
    return f"""<svg class="dfx-schematic-svg" viewBox="0 0 560 340" role="img" aria-label="Architectural schematic {esc(label_code)}">
  <title>Ducofex CNC Architectural Cross-Section ({esc(label_code)})</title>
  <rect class="dfx-draw-path" x="24" y="20" width="512" height="300" fill="none" stroke="currentColor" stroke-opacity="0.24" stroke-width="1"/>
  <rect class="dfx-draw-path" x="44" y="38" width="472" height="252" fill="none" stroke="currentColor" stroke-opacity="0.45" stroke-width="1.2"/>
  <!-- Linear Guideways & Ball Screw -->
  <line class="dfx-draw-path" x1="76" y1="112" x2="484" y2="112" stroke="currentColor" stroke-width="1.6"/>
  <line class="dfx-draw-path" x1="76" y1="136" x2="484" y2="136" stroke="#5E83FF" stroke-width="1.5" stroke-dasharray="6 3"/>
  <line class="dfx-draw-path" x1="76" y1="160" x2="484" y2="160" stroke="currentColor" stroke-width="1.6"/>
  <!-- Gantry Pillars -->
  <rect class="dfx-draw-path" x="72" y="64" width="20" height="196" fill="none" stroke="currentColor" stroke-width="1.5"/>
  <rect class="dfx-draw-path" x="468" y="64" width="20" height="196" fill="none" stroke="currentColor" stroke-width="1.5"/>
  <!-- Spindle Carriage -->
  <rect class="dfx-draw-path" x="236" y="78" width="88" height="106" fill="none" stroke="#5E83FF" stroke-width="1.8"/>
  <line class="dfx-draw-path" x1="280" y1="184" x2="280" y2="232" stroke="#5E83FF" stroke-width="2"/>
  <!-- Sloped Chip & Coolant Filtration Tray -->
  <polyline class="dfx-draw-path" points="72,260 468,274 468,286 72,286 72,260" fill="none" stroke="currentColor" stroke-opacity="0.55" stroke-width="1.2"/>
  <!-- Telemetry Sensor Nodes -->
  <circle class="dfx-pulse-node" cx="280" cy="232" r="4.5" fill="#5E83FF"/>
  <circle class="dfx-pulse-node" cx="96" cy="54" r="3.5" fill="#5E83FF"/>
  <circle class="dfx-pulse-node" cx="464" cy="274" r="3.5" fill="#5E83FF"/>
</svg>"""


def svg_uav_schematic() -> str:
    return """<svg class="dfx-schematic-svg" viewBox="0 0 560 300" role="img" aria-label="UAV-1 Tilt-Rotor architectural schematic">
  <title>Ducofex UAV-1 Dual Tilt-Rotor Architectural Geometry</title>
  <line class="dfx-draw-path" x1="280" y1="32" x2="280" y2="268" stroke="currentColor" stroke-opacity="0.2" stroke-width="1" stroke-dasharray="4 4"/>
  <!-- Wing Span -->
  <polygon class="dfx-draw-path" points="84,136 254,118 306,118 476,136 476,162 306,154 254,154 84,162" fill="none" stroke="currentColor" stroke-width="1.5"/>
  <!-- Fuselage -->
  <polygon class="dfx-draw-path" points="280,54 304,108 300,224 280,254 260,224 256,108" fill="none" stroke="currentColor" stroke-width="1.6"/>
  <!-- V-Tail -->
  <polyline class="dfx-draw-path" points="224,244 280,222 336,244" fill="none" stroke="currentColor" stroke-width="1.5"/>
  <!-- Wingtip Tilt-Rotor Nacelles & Rotor Disks -->
  <rect class="dfx-draw-path" x="68" y="122" width="22" height="48" fill="none" stroke="#5E83FF" stroke-width="1.8"/>
  <rect class="dfx-draw-path" x="470" y="122" width="22" height="48" fill="none" stroke="#5E83FF" stroke-width="1.8"/>
  <circle class="dfx-draw-path" cx="79" cy="146" r="46" fill="none" stroke="#5E83FF" stroke-opacity="0.5" stroke-width="1.2" stroke-dasharray="5 4"/>
  <circle class="dfx-draw-path" cx="481" cy="146" r="46" fill="none" stroke="#5E83FF" stroke-opacity="0.5" stroke-width="1.2" stroke-dasharray="5 4"/>
  <circle class="dfx-pulse-node" cx="79" cy="146" r="4" fill="#5E83FF"/>
  <circle class="dfx-pulse-node" cx="481" cy="146" r="4" fill="#5E83FF"/>
  <circle class="dfx-pulse-node" cx="280" cy="82" r="3.5" fill="#5E83FF"/>
</svg>"""


# ==============================================================================
# 1. INDEX.HTML
# ==============================================================================
def build_index() -> str:
    org_ld = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "Ducofex Industries",
        "url": "https://ducofex.com/",
        "logo": LOGO_ABS,
        "contactPoint": {
            "@type": "ContactPoint",
            "email": "info@ducofex.com",
            "contactType": "customer support and sales",
            "availableLanguage": ["en", "tr"],
        },
        "sameAs": [
            "https://www.instagram.com/ducofex",
            "https://www.youtube.com/@Ducofex",
        ],
    }
    site_ld = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "Ducofex Industries",
        "url": "https://ducofex.com/",
    }

    head = render_head(
        "index.html",
        "/",
        "CNC Machining Systems & Fabrication | Ducofex Industries",
        "CNC İşleme Sistemleri ve İmalat | Ducofex Industries",
        "Ducofex Industries engineers rigid CNC machining systems, workshop fabrication platforms, autonomous UAV R&D, and edge AI hardware in Istanbul.",
        "Ducofex Industries; İstanbul merkezli rijit CNC işleme sistemleri, atölye üretim platformları, taktik İHA Ar-Ge ve uç yapay zekâ donanımı geliştirir.",
        "website",
        [org_ld, site_ld],
    )

    body = f"""
<main id="main-content">
  <section class="dfx-hero">
    <div class="dfx-container dfx-hero-grid">
      <div>
        <span class="dfx-eyebrow" data-anime-hero {t_attrs("Ducofex Industries · Istanbul", "Ducofex Industries · İstanbul", "home.hero_eyebrow")}>Ducofex Industries · Istanbul</span>
        <h1 id="page-title" tabindex="-1" data-anime-hero {t_attrs("Rigid CNC systems engineered for real workshop output.", "Gerçek atölye üretimi için tasarlanmış rijit CNC sistemleri.", "home.h1")}>Rigid CNC systems engineered for real workshop output.</h1>
        <p class="dfx-hero-lead" data-anime-hero {t_attrs("We build enclosed, ball-screw CNC machining platforms that remove operational friction without sacrificing mechanical stiffness—backed by an Istanbul R&D studio advancing autonomous aviation and offline Edge AI.", "Mekanik rijitlikten ödün vermeden operasyonel karmaşıklığı ortadan kaldıran kapalı kabinli, vidalı milli CNC işleme platformları üretiyoruz; aynı çatı altında otonom havacılık ve çevrimdışı Edge AI Ar-Ge çalışmaları yürütüyoruz.", "home.hero_lead")}>We build enclosed, ball-screw CNC machining platforms that remove operational friction without sacrificing mechanical stiffness—backed by an Istanbul R&amp;D studio advancing autonomous aviation and offline Edge AI.</p>
        <div class="dfx-actions" data-anime-hero>
          <a class="dfx-btn" href="machines.html" {t_attrs("Explore CNC Machines", "CNC Makineleri İncele", "home.cta_primary")}>Explore CNC Machines</a>
          <a class="dfx-btn-secondary" href="contact-us.html" {t_attrs("Request Engineering Quote", "Mühendislik Teklifi İste", "home.cta_secondary")}>Request Engineering Quote</a>
        </div>
      </div>

      <div class="dfx-hero-visual" data-anime-hero>
        <canvas id="dfx-kinematic-canvas" class="dfx-canvas-stage" aria-label="Interactive 3-axis CNC gantry and enclosure kinematic projection" role="img"></canvas>
        <div class="dfx-schematic-caption">
          <span {t_attrs("3-AXIS BALL-SCREW KINEMATIC FRAME", "3 EKSEN VİDALI MİL KİNEMATİK ŞASİ")}>3-AXIS BALL-SCREW KINEMATIC FRAME</span>
          <span class="dfx-owner-input" {t_attrs("[OWNER INPUT: Studio Machine Photo Pending]", "[SAHİP GİRİŞİ: Stüdyo Makine Fotoğrafı Bekleniyor]", "home.hero_photo_placeholder")}>[OWNER INPUT: Studio Machine Photo Pending]</span>
        </div>
      </div>
    </div>
  </section>

  <section class="dfx-section">
    <div class="dfx-container dfx-split">
      <div class="dfx-split-sticky">
        <span class="dfx-eyebrow" {t_attrs("01 · Commercial Lineup", "01 · Ticari Ürün Hattı")}>01 · Commercial Lineup</span>
        <h2 {t_attrs("Two focused CNC platforms. Zero guesswork.", "Odaklı iki CNC platformu. Sıfır belirsizlik.", "home.lineup_h2")}>Two focused CNC platforms. Zero guesswork.</h2>
        <p class="dfx-split-intro" {t_attrs("Select the platform matched to your current duty cycle, floor footprint, and repeatability requirements, with a clean upgrade path as part volume grows.", "Mevcut çalışma döngünüze, atölye alanınıza ve tekrarlanabilirlik gereksinimlerinize uyan platformu seçin; parça hacminiz büyüdükçe kesintisiz ölçeklenin.", "home.lineup_intro")}>Select the platform matched to your current duty cycle, floor footprint, and repeatability requirements, with a clean upgrade path as part volume grows.</p>
        <div class="dfx-actions">
          <a class="dfx-link-arrow" href="machines.html#machine-comparison"><span {t_attrs("Compare Gen-1 vs. Gen-2 side by side", "Gen-1 ve Gen-2 platformlarını yan yana karşılaştır")}>Compare Gen-1 vs. Gen-2 side by side</span> <span aria-hidden="true">→</span></a>
        </div>
      </div>

      <div class="dfx-hairline-grid" data-anime-group>
        <article class="dfx-cell dfx-cell--surface" data-anime-item>
          <div>
            <span class="dfx-index" {t_attrs("PLATFORM 01 · WORKSHOP & PROTOTYPING", "PLATFORM 01 · ATÖLYE VE PROTOTİPLEME")}>PLATFORM 01 · WORKSHOP &amp; PROTOTYPING</span>
            <h3 {t_attrs("Ducofex Gen-1", "Ducofex Gen-1", "home.gen1_title")}>Ducofex Gen-1</h3>
            <p {t_attrs("Compact enclosed CNC platform built for design studios, university labs, custom fabricators, and R&D workshops stepping into dependable in-house machining.", "Tasarım stüdyoları, üniversite laboratuvarları, özel imalatçılar ve kurum içi talaşlı imalata güvenle geçmek isteyen Ar-Ge atölyeleri için kompakt kapalı CNC platformu.", "home.gen1_desc")}>Compact enclosed CNC platform built for design studios, university labs, custom fabricators, and R&amp;D workshops stepping into dependable in-house machining.</p>
          </div>
          <a class="dfx-link-arrow" href="gen-1.html"><span {t_attrs("Explore Gen-1 specifications", "Gen-1 teknik özelliklerini incele")}>Explore Gen-1 specifications</span> <span aria-hidden="true">→</span></a>
        </article>

        <article class="dfx-cell dfx-cell--surface" data-anime-item>
          <div>
            <span class="dfx-index" {t_attrs("PLATFORM 02 · REPEATABLE PRODUCTION", "PLATFORM 02 · TEKRARLANABİLİR ÜRETİM")}>PLATFORM 02 · REPEATABLE PRODUCTION</span>
            <h3 {t_attrs("Ducofex Gen-2", "Ducofex Gen-2", "home.gen2_title")}>Ducofex Gen-2</h3>
            <p {t_attrs("Higher-output CNC machining platform engineered for sustained cutting loads, batch repeatability, tighter delivery schedules, and scaling industrial operations.", "Sürekli kesme yükleri, seri tekrarlanabilirlik, sıkı teslimat takvimleri ve büyüyen endüstriyel operasyonlar için tasarlanan yüksek çıktılı CNC işleme platformu.", "home.gen2_desc")}>Higher-output CNC machining platform engineered for sustained cutting loads, batch repeatability, tighter delivery schedules, and scaling industrial operations.</p>
          </div>
          <a class="dfx-link-arrow" href="gen-2.html"><span {t_attrs("Explore Gen-2 specifications", "Gen-2 teknik özelliklerini incele")}>Explore Gen-2 specifications</span> <span aria-hidden="true">→</span></a>
        </article>
      </div>
    </div>
  </section>

  <section class="dfx-section">
    <div class="dfx-container dfx-split">
      <div class="dfx-split-sticky">
        <span class="dfx-eyebrow" {t_attrs("02 · Mechanical Philosophy", "02 · Mekanik Felsefe")}>02 · Mechanical Philosophy</span>
        <h2 {t_attrs("As intuitive as a 3D printer. Built like machine tools.", "3D yazıcı kadar yalın. Takım tezgâhı kadar rijit.", "home.mech_h2")}>As intuitive as a 3D printer. Built like machine tools.</h2>
        <p class="dfx-split-intro" {t_attrs("Desktop hobby routers compromise stiffness with belt drives and open frames. Industrial machining centers demand dedicated facility infrastructure. Ducofex bridges that gap.", "Masaüstü hobi tezgâhları kayışlı tahrik ve açık şasiyle rijitlikten ödün verir; ağır sanayi tezgâhları ise özel tesis altyapısı gerektirir. Ducofex tam bu boşluğu kapatır.", "home.mech_intro")}>Desktop hobby routers compromise stiffness with belt drives and open frames. Industrial machining centers demand dedicated facility infrastructure. Ducofex bridges that gap.</p>
      </div>

      <div class="dfx-ledger" data-anime-group>
        <div class="dfx-ledger-item" data-anime-item>
          <span class="dfx-index">01</span>
          <div>
            <h3 {t_attrs("Ball-Screw & Linear Guideway Motion", "Vidalı Mil ve Lineer Kızak Mekaniği")}>Ball-Screw &amp; Linear Guideway Motion</h3>
            <p {t_attrs("Belt-and-pulley axes stretch and skip teeth under reaction forces. Ducofex CNC architectures prioritize ball-screw transmission and precision linear guideways across axes, paired with high-torque stepper drive stages.", "Kayış-kasnak sistemleri kesme kuvvetleri altında esner ve diş sıyırır. Ducofex CNC mimarisi tüm eksenlerde vidalı mil aktarımı, lineer ray-araba yataklama ve yüksek torklu motor sürücü kademelerini esas alır.")}>Belt-and-pulley axes stretch and skip teeth under reaction forces. Ducofex CNC architectures prioritize ball-screw transmission and precision linear guideways across axes, paired with high-torque stepper drive stages.</p>
          </div>
        </div>

        <div class="dfx-ledger-item" data-anime-item>
          <span class="dfx-index">02</span>
          <div>
            <h3 {t_attrs("Dual-Layer Acrylic Containment & Filtration", "Çift Katmanlı Akrilik Kabin ve Filtrasyon")}>Dual-Layer Acrylic Containment &amp; Filtration</h3>
            <p {t_attrs("An inner acrylic chamber captures chips and mist above a sloped recirculation tray with integrated pump filtration, while electronics live isolated inside the outer cavity—leaving only sealed operator controls exposed.", "İç akrilik hazne, eğimli devirdaim tepsisi ve filtreli pompa hattıyla talaş ve soğutma sıvısını tamamen hapseder; elektronik donanım iki katman arasındaki yalıtılmış boşlukta korunur.")}>An inner acrylic chamber captures chips and mist above a sloped recirculation tray with integrated pump filtration, while electronics live isolated inside the outer cavity—leaving only sealed operator controls exposed.</p>
          </div>
        </div>

        <div class="dfx-ledger-item" data-anime-item>
          <span class="dfx-index">03</span>
          <div>
            <h3 {t_attrs("Local-Network Telemetry & Active Cabinet Safety", "Yerel Ağ Telemetrisi ve Aktif Kabin Güvenliği")}>Local-Network Telemetry &amp; Active Cabinet Safety</h3>
            <p {t_attrs("Gasket-sealed thermal and environmental sensors, onboard camera supervision over your local network, and integrated cabinet fire-suppression architecture support safer, cleaner workshop runs.", "Contalı sızdırmaz sıcaklık ve ortam sensörleri, yerel ağ üzerinden kamera izleme altyapısı ve dahili kabin yangın söndürme mimarisi daha güvenli atölye operasyonları sağlar.")}>Gasket-sealed thermal and environmental sensors, onboard camera supervision over your local network, and integrated cabinet fire-suppression architecture support safer, cleaner workshop runs.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="dfx-section">
    <div class="dfx-container">
      <span class="dfx-eyebrow" {t_attrs("03 · Polymathic R&D Divisions", "03 · Polimatik Ar-Ge Disiplinleri")}>03 · Polymathic R&amp;D Divisions</span>
      <h2 {t_attrs("One engineering house. Four interlocking disciplines.", "Tek mühendislik çatısı. Birbirini besleyen dört disiplin.", "home.rnd_h2")}>One engineering house. Four interlocking disciplines.</h2>
      <p style="margin-block: 20px 56px;" {t_attrs("Unlike single-product assembly shops, Ducofex Industries operates as a multidisciplinary R&D workshop where precision CNC manufacturing directly enables autonomous tactical aviation, offline cultural Edge AI, and cryptographic software.", "Tek bir dikey ürüne sıkışmış klasik montaj firmalarından farklı olarak Ducofex Industries; hassas CNC imalatının doğrudan otonom taktik havacılığı, çevrimdışı kültürel Edge AI sistemlerini ve kriptografik yazılımları beslediği çok alanlı bir Ar-Ge merkezidir.", "home.rnd_intro")}>Unlike single-product assembly shops, Ducofex Industries operates as a multidisciplinary R&amp;D workshop where precision CNC manufacturing directly enables autonomous tactical aviation, offline cultural Edge AI, and cryptographic software.</p>

      <div class="dfx-hairline-grid" data-anime-group>
        <article class="dfx-cell" data-anime-item>
          <div>
            <span class="dfx-status-tag" {t_attrs("Active Commercial", "Aktif Ticari Hat")}>Active Commercial</span>
            <h3 style="margin-block-start:18px;" {t_attrs("CNC & Additive Fabrication", "CNC ve Katmanlı İmalat")}>CNC &amp; Additive Fabrication</h3>
            <p {t_attrs("Gen-1 and Gen-2 enclosed CNC platforms complemented by carbon-fiber polymer (PETG-CF, ASA, PC-ABS) additive workflows and fabrication-ready CAD fixtures.", "Karbon fiber takviyeli polimer (PETG-CF, ASA, PC-ABS) katmanlı üretim iş akışları ve üretime hazır CAD aparatlarıyla bütünleşen Gen-1 ve Gen-2 kapalı CNC platformları.")}>Gen-1 and Gen-2 enclosed CNC platforms complemented by carbon-fiber polymer (PETG-CF, ASA, PC-ABS) additive workflows and fabrication-ready CAD fixtures.</p>
          </div>
          <a class="dfx-link-arrow" href="machines.html"><span {t_attrs("View CNC machine catalog", "CNC makine kataloğunu incele")}>View CNC machine catalog</span> <span aria-hidden="true">→</span></a>
        </article>

        <article class="dfx-cell" data-anime-item>
          <div>
            <span class="dfx-status-tag" {t_attrs("R&D Program · 2027–2029", "Ar-Ge Programı · 2027–2029")}>R&amp;D Program · 2027–2029</span>
            <h3 style="margin-block-start:18px;" {t_attrs("Tactical Wildfire-Response UAVs", "Taktik Yangınla Mücadele İHA Sistemleri")}>Tactical Wildfire-Response UAVs</h3>
            <p {t_attrs("Sub-25 kg dual tilt-rotor VTOL aircraft, heavy-lift canyon hexacopters, LoRa dropsonde microclimate pods, biodegradable kinetic suppression darts, and live AI firebreak simulation.", "25 kg altı çift tilt-rotor VTOL hava aracı, kanyon tipi ağır yük heksakopteri, LoRa mikroklima dropsonde podları, biyobozunur kinetik söndürme dartları ve canlı AI yayılım simülasyonu.")}>Sub-25 kg dual tilt-rotor VTOL aircraft, heavy-lift canyon hexacopters, LoRa dropsonde microclimate pods, biodegradable kinetic suppression darts, and live AI firebreak simulation.</p>
          </div>
          <a class="dfx-link-arrow" href="about-us.html#tactical-aviation"><span {t_attrs("Inspect UAV system architecture", "İHA sistem mimarisini incele")}>Inspect UAV system architecture</span> <span aria-hidden="true">→</span></a>
        </article>

        <article class="dfx-cell" data-anime-item>
          <div>
            <span class="dfx-status-tag" {t_attrs("Coming Soon · Edge AI", "Yakında · Uç Yapay Zekâ")}>Coming Soon · Edge AI</span>
            <h3 style="margin-block-start:18px;" {t_attrs("LokumAI Cultural Heritage Kiosk", "LokumAI Dijital Miras Kiosku")}>LokumAI Cultural Heritage Kiosk</h3>
            <p {t_attrs("100% offline, single-box Edge AI museum and exhibition kiosk enabling emotion-aware real-time dialogue with restored historical literary figures at 60 FPS—zero cloud dependency.", "Müze ve kültür fuarlarında restore edilmiş tarihi edebi şahsiyetlerle 60 FPS hızında, duygu duyarlı gerçek zamanlı söyleşi sunan %100 çevrimdışı tek kutu Edge AI kiosku.")}>100% offline, single-box Edge AI museum and exhibition kiosk enabling emotion-aware real-time dialogue with restored historical literary figures at 60 FPS—zero cloud dependency.</p>
          </div>
          <a class="dfx-link-arrow" href="lokumai.html"><span {t_attrs("Preview LokumAI architecture", "LokumAI mimarisini incele")}>Preview LokumAI architecture</span> <span aria-hidden="true">→</span></a>
        </article>

        <article class="dfx-cell" data-anime-item>
          <div>
            <span class="dfx-status-tag" {t_attrs("Software R&D", "Yazılım Ar-Ge")}>Software R&amp;D</span>
            <h3 style="margin-block-start:18px;" {t_attrs("Ducoshare Zero-Knowledge P2P", "Ducoshare Sıfır Bilgi İspatlı P2P")}>Ducoshare Zero-Knowledge P2P</h3>
            <p {t_attrs("Memory-safe Rust and C++ communication tools combining WebRTC, Libsodium end-to-end encryption, zero-knowledge authorization, and zero-copy local streaming.", "WebRTC, Libsodium uçtan uca şifreleme, sıfır bilgi ispatı (ZKP) tabanlı yetkilendirme ve sıfır kopyalı yüksek hızlı veri aktarımını birleştiren Rust/C++ tabanlı gizlilik yazılımı.")}>Memory-safe Rust and C++ communication tools combining WebRTC, Libsodium end-to-end encryption, zero-knowledge authorization, and zero-copy local streaming.</p>
          </div>
          <a class="dfx-link-arrow" href="about-us.html#cryptography-software"><span {t_attrs("Read software & security vision", "Yazılım ve güvenlik vizyonunu oku")}>Read software &amp; security vision</span> <span aria-hidden="true">→</span></a>
        </article>
      </div>
    </div>
  </section>

  <section class="dfx-section">
    <div class="dfx-container dfx-split">
      <div>
        <span class="dfx-eyebrow" {t_attrs("04 · Direct Engineering Consultation", "04 · Doğrudan Mühendislik Görüşmesi")}>04 · Direct Engineering Consultation</span>
        <h2 {t_attrs("Talk directly with the engineers building the hardware.", "Donanımı tasarlayan mühendislerle doğrudan görüşün.", "home.cta_bottom_h2")}>Talk directly with the engineers building the hardware.</h2>
      </div>
      <div>
        <p {t_attrs("Whether you are sizing a Gen-1 or Gen-2 CNC platform for your workshop, exploring regional distribution, or collaborating on autonomous field pilots, share your material workload and timeline for a direct technical assessment.", "İster atölyeniz için Gen-1 veya Gen-2 CNC platformu seçiyor olun, ister bölgesel distribütörlük veya otonom saha pilotları planlayın; malzeme iş yükünüzü ve takviminizi paylaşarak doğrudan teknik değerlendirme alın.", "home.cta_bottom_p")}>Whether you are sizing a Gen-1 or Gen-2 CNC platform for your workshop, exploring regional distribution, or collaborating on autonomous field pilots, share your material workload and timeline for a direct technical assessment.</p>
        <div class="dfx-actions">
          <a class="dfx-btn" href="contact-us.html" {t_attrs("Start a Quote Conversation", "Teklif Görüşmesi Başlat")}>Start a Quote Conversation</a>
          <a class="dfx-btn-secondary" href="partners.html" {t_attrs("Explore Partnership Tracks", "İş Ortaklığı Yollarını İncele")}>Explore Partnership Tracks</a>
        </div>
      </div>
    </div>
  </section>
</main>"""

    return head + "\n" + render_header("index.html") + body + "\n" + render_footer()


# ==============================================================================
# 2. MACHINES.HTML
# ==============================================================================
def build_machines() -> str:
    bc_ld = make_breadcrumb_ld([
        (f"{SITE_URL}/", "Home"),
        (f"{SITE_URL}/machines.html", "Machines"),
    ])

    faqs = [
        (
            "m1",
            "How do I decide between the Ducofex Gen-1 and Gen-2 CNC platforms?",
            "Ducofex Gen-1 ile Gen-2 CNC platformları arasında nasıl karar vermeliyim?",
            "Choose Gen-1 if you need a compact, enclosed first CNC system for prototyping, R&D fixtures, education, or short-run custom parts. Choose Gen-2 if your team runs repeatable batch production, heavier cutting schedules, or delivery-bound client manufacturing.",
            "Prototipleme, Ar-Ge aparatları, eğitim veya kısa seri özel parçalar için kompakt ve kapalı bir ilk CNC sistemine ihtiyacınız varsa Gen-1’i seçin. Ekibiniz tekrarlanabilir seri üretim, yoğun kesme takvimleri veya termin taahhütlü müşteri işleri yürütüyorsa Gen-2 doğru tercihtir.",
        ),
        (
            "m2",
            "How does the quoting and consultation process work at Ducofex Industries?",
            "Ducofex Industries’de tekliflendirme ve teknik danışmanlık süreci nasıl işler?",
            "Every machine inquiry starts with a technical workload review rather than an automated cart. Send your target materials, typical part dimensions, tolerances, and facility constraints via our contact page, and our engineering team recommends the exact Gen-1 or Gen-2 configuration and lead-time proposal.",
            "Her makine talebi otomatik bir sepet akışı yerine teknik iş yükü analiziyle başlar. Hedef malzemelerinizi, tipik parça ölçülerinizi, tolerans beklentinizi ve atölye koşullarınızı iletişim sayfamızdan ilettiğinizde mühendislik ekibimiz doğru Gen-1 veya Gen-2 konfigürasyonunu ve termin teklifini sunar.",
        ),
        (
            "m3",
            "Is there a structured upgrade path if we start on Gen-1 and scale to Gen-2 later?",
            "Gen-1 ile başlayıp ileride Gen-2’ye geçmek istediğimizde net bir yükseltme yolu var mı?",
            "Yes. Both platforms share Ducofex’s GRBL-compatible motion control philosophy, dual-layer containment approach, and CAM workflow conventions—allowing operators trained on Gen-1 to transition into Gen-2 batch production while retaining Gen-1 as a dedicated prototyping cell.",
            "Evet. Her iki platform da Ducofex’in GRBL uyumlu hareket kontrol felsefesini, çift katmanlı kapalı kabin yaklaşımını ve CAM iş akışı standartlarını paylaşır; böylece Gen-1 üzerinde yetişen operatörler Gen-1’i özel prototip hücresi olarak korurken Gen-2 seri üretimine zahmetsizce geçebilir.",
        ),
        (
            "m4",
            "Can Ducofex accommodate custom workholding, enclosure sensors, or partner integrations?",
            "Ducofex özel bağlama aparatları, kabin sensörleri veya kurumsal entegrasyon taleplerini destekliyor mu?",
            "Yes. Because we design our mechanical enclosures, ball-screw stages, and local-network sensor modules in-house in Istanbul, we evaluate custom workholding, specialized filtration, and distributor or OEM partnership requests directly during consultation.",
            "Evet. Mekanik kabinlerimizi, vidalı mil eksenlerimizi ve yerel ağ sensör modüllerimizi İstanbul’da kendi bünyemizde geliştirdiğimiz için özel bağlama çözümleri, filtrasyon uyarlamaları ve distribütörlük veya OEM iş birliği taleplerini doğrudan görüşme aşamasında değerlendiriyoruz.",
        ),
    ]
    faq_html, faq_ld = make_faq_section_and_ld(
        "Frequently asked questions about Ducofex CNC platforms.",
        "Ducofex CNC platformları hakkında sıkça sorulan sorular.",
        "Straight answers on workload fit, engineering consultation, scaling from Gen-1 to Gen-2, and custom workshop requirements.",
        "İş yükü uyumu, mühendislik danışmanlığı, Gen-1’den Gen-2’ye ölçeklenme ve özel atölye talepleri hakkında net yanıtlar.",
        faqs,
    )

    head = render_head(
        "machines.html",
        "/machines.html",
        "CNC Machine Catalog: Gen-1 & Gen-2 | Ducofex Industries",
        "CNC Makine Kataloğu: Gen-1 ve Gen-2 | Ducofex Industries",
        "Compare Ducofex Gen-1 workshop and Gen-2 production CNC systems. Review ball-screw mechanics, containment architecture, workloads, and consultation paths.",
        "Ducofex Gen-1 atölye ve Gen-2 üretim CNC sistemlerini karşılaştırın. Vidalı mil mekaniğini, kapalı kabin yapısını ve teklif sürecini hemen inceleyin.",
        "website",
        [bc_ld, faq_ld],
    )

    breadcrumbs = render_breadcrumbs([
        ("/", "Home", "Ana Sayfa"),
        ("machines.html", "Machines", "Makineler"),
    ])

    body = f"""
<main id="main-content">
  {breadcrumbs}
  <section class="dfx-hero">
    <div class="dfx-container dfx-hero-grid">
      <div>
        <span class="dfx-eyebrow" data-anime-hero {t_attrs("CNC Machine Catalog", "CNC Makine Kataloğu", "machines.eyebrow")}>CNC Machine Catalog</span>
        <h1 id="page-title" tabindex="-1" data-anime-hero {t_attrs("Workshop and production CNC systems built on rigid mechanics.", "Rijit mekanik üzerine kurulu atölye ve üretim CNC sistemleri.", "machines.h1")}>Workshop and production CNC systems built on rigid mechanics.</h1>
        <p class="dfx-hero-lead" data-anime-hero {t_attrs("Our CNC catalog is intentionally distilled to two platforms: Gen-1 for compact prototyping and custom fabrication shops, and Gen-2 for sustained, repeatable production throughput.", "CNC kataloğumuz bilinçli olarak iki net platforma odaklanır: kompakt prototipleme ve özel imalat atölyeleri için Gen-1; kesintisiz ve tekrarlanabilir seri üretim çıktısı için Gen-2.", "machines.lead")}>Our CNC catalog is intentionally distilled to two platforms: Gen-1 for compact prototyping and custom fabrication shops, and Gen-2 for sustained, repeatable production throughput.</p>
        <div class="dfx-actions" data-anime-hero>
          <a class="dfx-btn" href="#machine-comparison" {t_attrs("Compare Gen-1 vs. Gen-2", "Gen-1 ve Gen-2 Karşılaştır")}>Compare Gen-1 vs. Gen-2</a>
          <a class="dfx-btn-secondary" href="contact-us.html" {t_attrs("Request Workload Fit Review", "İş Yükü Uygunluk Analizi İste")}>Request Workload Fit Review</a>
        </div>
      </div>

      <div class="dfx-media-frame" data-anime-hero>
        {svg_cnc_schematic("GEN-1 / GEN-2 SHARED KINEMATICS")}
        <div class="dfx-schematic-caption">
          <span {t_attrs("DUAL-LAYER CONTAINMENT · BALL-SCREW AXES", "ÇİFT KATMANLI KABİN · VİDALI MİL EKSENLER")}>DUAL-LAYER CONTAINMENT · BALL-SCREW AXES</span>
          <span class="dfx-owner-input" {t_attrs("[OWNER INPUT: Lineup Photo Pending]", "[SAHİP GİRİŞİ: Katalog Fotoğrafı Bekleniyor]", "machines.photo_placeholder")}>[OWNER INPUT: Lineup Photo Pending]</span>
        </div>
      </div>
    </div>
  </section>

  <section class="dfx-section">
    <div class="dfx-container">
      <span class="dfx-eyebrow" {t_attrs("01 · Platform Selection", "01 · Platform Seçimi")}>01 · Platform Selection</span>
      <h2 style="margin-block-end: 48px;" {t_attrs("Select the CNC architecture matched to your operating stage.", "Operasyon aşamanıza uyan CNC mimarisini seçin.", "machines.platforms_h2")}>Select the CNC architecture matched to your operating stage.</h2>

      <div class="dfx-hairline-grid" data-anime-group>
        <article class="dfx-cell dfx-cell--surface" data-anime-item>
          <div>
            <span class="dfx-index" {t_attrs("GEN-1 · COMPACT WORKSHOP CNC", "GEN-1 · KOMPAKT ATÖLYE CNC")}>GEN-1 · COMPACT WORKSHOP CNC</span>
            <h3 {t_attrs("Ducofex Gen-1 Compact Workshop System", "Ducofex Gen-1 Kompakt Atölye Sistemi")}>Ducofex Gen-1 Compact Workshop System</h3>
            <p {t_attrs("Engineered for R&D labs, hardware startups, architectural modelmakers, and custom shops bringing precision milling in-house without dedicating industrial floor space.", "Endüstriyel fabrika alanı ayırmadan hassas talaşlı imalatı kendi bünyesine taşımak isteyen Ar-Ge laboratuvarları, donanım girişimleri ve özel atölyeler için geliştirildi.")}>Engineered for R&amp;D labs, hardware startups, architectural modelmakers, and custom shops bringing precision milling in-house without dedicating industrial floor space.</p>
            <p {t_attrs("Features enclosed dual-acrylic chip and mist containment, ball-screw motion architecture, and clean operator onboarding.", "Çift katmanlı akrilik talaş ve sıvı yalıtımı, vidalı mil hareket mimarisi ve hızlı operatör adaptasyonu sunar.")}>Features enclosed dual-acrylic chip and mist containment, ball-screw motion architecture, and clean operator onboarding.</p>
          </div>
          <div class="dfx-actions" style="margin-block-start: 16px;">
            <a class="dfx-btn" href="gen-1.html" {t_attrs("Inspect Gen-1 Specifications", "Gen-1 Özelliklerini İncele")}>Inspect Gen-1 Specifications</a>
            <a class="dfx-btn-secondary" href="contact-us.html" {t_attrs("Quote Gen-1", "Gen-1 Teklifi Al")}>Quote Gen-1</a>
          </div>
        </article>

        <article class="dfx-cell dfx-cell--surface" data-anime-item>
          <div>
            <span class="dfx-index" {t_attrs("GEN-2 · INDUSTRIAL PRODUCTION CNC", "GEN-2 · ENDÜSTRİYEL ÜRETİM CNC")}>GEN-2 · INDUSTRIAL PRODUCTION CNC</span>
            <h3 {t_attrs("Ducofex Gen-2 Production Machining System", "Ducofex Gen-2 Üretim İşleme Sistemi")}>Ducofex Gen-2 Production Machining System</h3>
            <p {t_attrs("Built for growing fabrication businesses and production engineering teams executing repeatable part runs, longer duty cycles, and strict customer delivery schedules.", "Tekrarlanabilir parça serileri, uzun çalışma vardiyaları ve sıkı müşteri teslim takvimleri yürüten büyüyen imalat işletmeleri ile üretim ekipleri için tasarlandı.")}>Built for growing fabrication businesses and production engineering teams executing repeatable part runs, longer duty cycles, and strict customer delivery schedules.</p>
            <p {t_attrs("Reinforces structural rigidity, high-torque axis drive authority, coolant recirculation filtration, and continuous local-network monitoring.", "Yapısal rijitliği, yüksek torklu eksen tahrik gücünü, soğutma sıvısı devirdaim filtrasyonunu ve kesintisiz yerel ağ izlemesini üst seviyeye taşır.")}>Reinforces structural rigidity, high-torque axis drive authority, coolant recirculation filtration, and continuous local-network monitoring.</p>
          </div>
          <div class="dfx-actions" style="margin-block-start: 16px;">
            <a class="dfx-btn" href="gen-2.html" {t_attrs("Inspect Gen-2 Specifications", "Gen-2 Özelliklerini İncele")}>Inspect Gen-2 Specifications</a>
            <a class="dfx-btn-secondary" href="contact-us.html" {t_attrs("Quote Gen-2", "Gen-2 Teklifi Al")}>Quote Gen-2</a>
          </div>
        </article>
      </div>
    </div>
  </section>

  <section class="dfx-section" id="machine-comparison">
    <div class="dfx-container">
      <span class="dfx-eyebrow" {t_attrs("02 · Technical & Commercial Comparison", "02 · Teknik ve Ticari Karşılaştırma")}>02 · Technical &amp; Commercial Comparison</span>
      <h2 style="margin-block-end: 18px;" {t_attrs("Gen-1 vs. Gen-2 platform comparison.", "Gen-1 ve Gen-2 platform karşılaştırması.", "machines.comp_h2")}>Gen-1 vs. Gen-2 platform comparison.</h2>
      <p style="margin-block-end: 44px;" {t_attrs("Evaluate buyer stage, workshop footprint, mechanical drive architecture, typical workloads, and long-term scale-up paths before moving into individual technical specifications.", "Tekil teknik şartnamelere geçmeden önce alıcı aşamasını, atölye yerleşimini, mekanik tahrik mimarisini, tipik iş yüklerini ve uzun vadeli büyüme yolunu karşılaştırın.")}>Evaluate buyer stage, workshop footprint, mechanical drive architecture, typical workloads, and long-term scale-up paths before moving into individual technical specifications.</p>

      <div tabindex="0" role="region" aria-labelledby="comparison-caption" class="dfx-table-wrapper">
        <table class="dfx-table">
          <caption id="comparison-caption" {t_attrs("Ducofex Gen-1 vs. Gen-2 CNC System Matrix", "Ducofex Gen-1 ve Gen-2 CNC Sistem Karşılaştırma Tablosu")}>Ducofex Gen-1 vs. Gen-2 CNC System Matrix</caption>
          <thead>
            <tr>
              <th scope="col" {t_attrs("Evaluation Criterion", "Değerlendirme Kriteri")}>Evaluation Criterion</th>
              <th scope="col" {t_attrs("Ducofex Gen-1 (Workshop)", "Ducofex Gen-1 (Atölye)")}>Ducofex Gen-1 (Workshop)</th>
              <th scope="col" {t_attrs("Ducofex Gen-2 (Production)", "Ducofex Gen-2 (Üretim)")}>Ducofex Gen-2 (Production)</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <th scope="row" {t_attrs("Buyer Stage", "Alıcı Aşaması")}>Buyer Stage</th>
              <td data-col-label="Gen-1" {t_attrs("First commercial CNC acquisition; transitioning from outsourced machining or 3D printing into in-house subtractive fabrication.", "İlk ticari CNC yatırımı; dış fason işlemeden veya yalnızca 3D baskıdan kurum içi talaşlı imalata geçiş aşaması.")}>First commercial CNC acquisition; transitioning from outsourced machining or 3D printing into in-house subtractive fabrication.</td>
              <td data-col-label="Gen-2" {t_attrs("Established machining demand; scaling throughput, repeatability, and commercial delivery capacity.", "Kanıtlanmış işleme talebi; üretim kapasitesini, tekrarlanabilirliği ve ticari teslimat hızını ölçekleme aşaması.")}>Established machining demand; scaling throughput, repeatability, and commercial delivery capacity.</td>
            </tr>
            <tr>
              <th scope="row" {t_attrs("Ideal Workshop Profile", "İdeal Atölye Profili")}>Ideal Workshop Profile</th>
              <td data-col-label="Gen-1" {t_attrs("R&D studios, engineering labs, custom makerspaces, and compact workshops requiring clean, low-noise enclosed operation.", "Temiz, kapalı ve kompakt çalışma gerektiren Ar-Ge stüdyoları, mühendislik laboratuvarları ve butik üretim atölyeleri.")}>R&amp;D studios, engineering labs, custom makerspaces, and compact workshops requiring clean, low-noise enclosed operation.</td>
              <td data-col-label="Gen-2" {t_attrs("Production-focused fabrication shops, industrial suppliers, and multi-shift technical manufacturing cells.", "Üretim odaklı imalat atölyeleri, endüstriyel yan sanayi tedarikçileri ve çok vardiyalı teknik üretim hücreleri.")}>Production-focused fabrication shops, industrial suppliers, and multi-shift technical manufacturing cells.</td>
            </tr>
            <tr>
              <th scope="row" {t_attrs("Typical Workloads", "Tipik İş Yükleri")}>Typical Workloads</th>
              <td data-col-label="Gen-1" {t_attrs("Functional prototypes, UAV/robotics structural brackets, custom jigs, fixtures, and short-run precision batches.", "Fonksiyonel prototipler, İHA/robotik yapısal bağlantı parçaları, özel aparatlar, fikstürler ve kısa seri üretimler.")}>Functional prototypes, UAV/robotics structural brackets, custom jigs, fixtures, and short-run precision batches.</td>
              <td data-col-label="Gen-2" {t_attrs("Repeatable batch production runs, heavier material removal schedules, and contract fabrication deliverables.", "Tekrarlanabilir seri parça üretimi, daha yüksek talaş kaldırma programları ve sözleşmeli imalat teslimatları.")}>Repeatable batch production runs, heavier material removal schedules, and contract fabrication deliverables.</td>
            </tr>
            <tr>
              <th scope="row" {t_attrs("Motion & Drive Architecture", "Hareket ve Tahrik Mimarisi")}>Motion &amp; Drive Architecture</th>
              <td data-col-label="Gen-1" {t_attrs("Ball-screw and linear guideway axes eliminating belt stretch, paired with high-torque workshop stepper drive stages.", "Kayış esnemesini ortadan kaldıran vidalı mil ve lineer ray-araba eksenler ile yüksek torklu atölye sınıfı motor sürücüleri.")}>Ball-screw and linear guideway axes eliminating belt stretch, paired with high-torque workshop stepper drive stages.</td>
              <td data-col-label="Gen-2" {t_attrs("Heavy-duty ball-screw and precision linear guideway assemblies tuned for sustained cutting reaction forces.", "Sürekli kesme tepki kuvvetlerine göre güçlendirilmiş ağır hizmet vidalı mil ve hassas lineer kızak yataklaması.")}>Heavy-duty ball-screw and precision linear guideway assemblies tuned for sustained cutting reaction forces.</td>
            </tr>
            <tr>
              <th scope="row" {t_attrs("Containment & Safety", "Kabin ve Güvenlik")}>Containment &amp; Safety</th>
              <td data-col-label="Gen-1" {t_attrs("Dual-layer acrylic chamber, sloped chip/coolant filtration tray, isolated electronics cavity, local sensor telemetry, and cabinet fire-suppression module.", "Çift katmanlı akrilik hazne, eğimli talaş/yağ filtrasyon tepsisi, yalıtılmış elektronik boşluğu, sensör telemetrisi ve dahili yangın söndürme modülü.")}>Dual-layer acrylic chamber, sloped chip/coolant filtration tray, isolated electronics cavity, local sensor telemetry, and cabinet fire-suppression module.</td>
              <td data-col-label="Gen-2" {t_attrs("Industrial-duty dual-layer containment, continuous coolant recirculation pump filtration, local-network camera/thermal telemetry, and active fire suppression.", "Endüstriyel çift katmanlı kabin, kesintisiz soğutma sıvısı devirdaim filtrasyonu, yerel ağ kamera/termal telemetrisi ve aktif yangın söndürme.")}>Industrial-duty dual-layer containment, continuous coolant recirculation pump filtration, local-network camera/thermal telemetry, and active fire suppression.</td>
            </tr>
            <tr>
              <th scope="row" {t_attrs("Working Envelope & Power", "Çalışma Hacmi ve Güç")}>Working Envelope &amp; Power</th>
              <td data-col-label="Gen-1"><span class="dfx-owner-input" {t_attrs("[OWNER INPUT: Gen-1 Working Area & Spindle kW]", "[SAHİP GİRİŞİ: Gen-1 Çalışma Alanı ve Spindle kW]", "machines.comp_gen1_spec")}>[OWNER INPUT: Gen-1 Working Area &amp; Spindle kW]</span></td>
              <td data-col-label="Gen-2"><span class="dfx-owner-input" {t_attrs("[OWNER INPUT: Gen-2 Working Area & Spindle kW]", "[SAHİP GİRİŞİ: Gen-2 Çalışma Alanı ve Spindle kW]", "machines.comp_gen2_spec")}>[OWNER INPUT: Gen-2 Working Area &amp; Spindle kW]</span></td>
            </tr>
            <tr>
              <th scope="row" {t_attrs("Scale-Up Path", "Ölçeklenme Yolu")}>Scale-Up Path</th>
              <td data-col-label="Gen-1" {t_attrs("Validate products and train operators on Gen-1, then add Gen-2 for volume runs while keeping Gen-1 dedicated to rapid R&D setups.", "Ürünleri doğrulayıp operatörleri Gen-1’de yetiştirin; hacim arttığında seri işler için Gen-2 ekleyip Gen-1’i hızlı Ar-Ge hücresi olarak koruyun.")}>Validate products and train operators on Gen-1, then add Gen-2 for volume runs while keeping Gen-1 dedicated to rapid R&amp;D setups.</td>
              <td data-col-label="Gen-2" {t_attrs("Expand multi-machine production cells and integrate hybrid additive fixtures or custom automation partnerships with Ducofex.", "Çoklu makine üretim hücrelerine genişleyin ve Ducofex ile hibrit katmanlı aparat veya özel otomasyon ortaklıkları kurun.")}>Expand multi-machine production cells and integrate hybrid additive fixtures or custom automation partnerships with Ducofex.</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  {faq_html}

  <section class="dfx-section--tight">
    <div class="dfx-container dfx-split">
      <div>
        <h2 {t_attrs("Need an engineering fit recommendation?", "Mühendislik uygunluk önerisine mi ihtiyacınız var?")}>Need an engineering fit recommendation?</h2>
      </div>
      <div>
        <p {t_attrs("Share your target stock materials, tolerances, and monthly part volume. We will advise honestly whether Gen-1, Gen-2, or a custom partnership scope fits best.", "İşleyeceğiniz malzeme türlerini, tolerans beklentinizi ve aylık parça hacminizi paylaşın; Gen-1, Gen-2 veya özel bir iş birliği kapsamından hangisinin doğru olduğunu şeffafça önerelim.")}>Share your target stock materials, tolerances, and monthly part volume. We will advise honestly whether Gen-1, Gen-2, or a custom partnership scope fits best.</p>
        <div class="dfx-actions">
          <a class="dfx-btn" href="contact-us.html" {t_attrs("Request CNC Consultation", "CNC Danışmanlığı İste")}>Request CNC Consultation</a>
          <a class="dfx-btn-secondary" href="printing-3d.html" {t_attrs("Explore Hybrid 3D Printing R&D", "Hibrit 3D Baskı Ar-Ge’sini İncele")}>Explore Hybrid 3D Printing R&amp;D</a>
        </div>
      </div>
    </div>
  </section>
</main>"""

    return head + "\n" + render_header("machines.html") + body + "\n" + render_footer()


# ==============================================================================
# 3 & 4. PRODUCT PAGES: GEN-1.HTML & GEN-2.HTML
# ==============================================================================
def build_product_page(
    filename: str,
    model_code: str,
    title_en: str,
    title_tr: str,
    desc_en: str,
    desc_tr: str,
    product_name_ld: str,
    eyebrow_en: str,
    eyebrow_tr: str,
    h1_en: str,
    h1_tr: str,
    lead_en: str,
    lead_tr: str,
    other_href: str,
    other_cta_en: str,
    other_cta_tr: str,
    pillars: list[tuple[str, str, str, str]],
    specs: list[tuple[str, str, str, str, str]],
    faqs: list[tuple[str, str, str, str, str]],
) -> str:
    bc_ld = make_breadcrumb_ld([
        (f"{SITE_URL}/", "Home"),
        (f"{SITE_URL}/machines.html", "Machines"),
        (f"{SITE_URL}/{filename}", model_code),
    ])
    product_ld = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": product_name_ld,
        "brand": {
            "@type": "Brand",
            "name": "Ducofex Industries",
        },
        "description": desc_en,
        "image": OG_IMAGE,
        "url": f"{SITE_URL}/{filename}",
        "category": "CNC Machining Systems",
    }
    faq_html, faq_ld = make_faq_section_and_ld(
        f"Buyer questions about Ducofex {model_code}.",
        f"Ducofex {model_code} hakkında sıkça sorulan alıcı soruları.",
        f"Practical answers on workshop readiness, quoting, upgrade continuity, and technical customization for {model_code}.",
        f"{model_code} için atölye hazırlığı, teklif süreci, yükseltme sürekliliği ve teknik özelleştirme yanıtları.",
        faqs,
    )

    head = render_head(
        filename,
        f"/{filename}",
        title_en,
        title_tr,
        desc_en,
        desc_tr,
        "product",
        [bc_ld, product_ld, faq_ld],
    )

    breadcrumbs = render_breadcrumbs([
        ("/", "Home", "Ana Sayfa"),
        ("machines.html", "Machines", "Makineler"),
        (filename, model_code, model_code),
    ])

    pillar_cells = []
    for idx, (p_title_en, p_title_tr, p_desc_en, p_desc_tr) in enumerate(pillars, 1):
        pillar_cells.append(
            f"""<article class="dfx-cell" data-anime-item>
          <div>
            <span class="dfx-index">0{idx}</span>
            <h3 {t_attrs(p_title_en, p_title_tr)}>{esc(p_title_en)}</h3>
            <p {t_attrs(p_desc_en, p_desc_tr)}>{esc(p_desc_en)}</p>
          </div>
        </article>"""
        )

    spec_rows = []
    for spec_id, label_en, label_tr, val_en, val_tr in specs:
        is_placeholder = "[OWNER INPUT:" in val_en
        val_cls = ' class="dfx-owner-input"' if is_placeholder else ""
        spec_rows.append(
            f"""<tr>
              <th scope="row" {t_attrs(label_en, label_tr)}>{esc(label_en)}</th>
              <td data-col-label="Specification"><span{val_cls} {t_attrs(val_en, val_tr, spec_id)}>{esc(val_en)}</span></td>
            </tr>"""
        )

    prefix = model_code.lower().replace("-", "")
    body = f"""
<main id="main-content">
  {breadcrumbs}
  <section class="dfx-hero">
    <div class="dfx-container dfx-hero-grid">
      <div>
        <span class="dfx-eyebrow" data-anime-hero {t_attrs(eyebrow_en, eyebrow_tr, f"{prefix}.eyebrow")}>{esc(eyebrow_en)}</span>
        <h1 id="page-title" tabindex="-1" data-anime-hero {t_attrs(h1_en, h1_tr, f"{prefix}.h1")}>{esc(h1_en)}</h1>
        <p class="dfx-hero-lead" data-anime-hero {t_attrs(lead_en, lead_tr, f"{prefix}.lead")}>{esc(lead_en)}</p>
        <div class="dfx-actions" data-anime-hero>
          <a class="dfx-btn" href="contact-us.html" {t_attrs(f"Request {model_code} Quote & Consultation", f"{model_code} Teklif ve Danışmanlık İste")}>Request {esc(model_code)} Quote &amp; Consultation</a>
          <a class="dfx-btn-secondary" href="machines.html#machine-comparison" {t_attrs("View Gen-1 vs. Gen-2 Comparison Table", "Gen-1 ve Gen-2 Karşılaştırma Tablosu")}>View Gen-1 vs. Gen-2 Comparison Table</a>
        </div>
      </div>

      <div class="dfx-media-frame" data-anime-hero>
        {svg_cnc_schematic(f"DUCOFEX {model_code.upper()}")}
        <div class="dfx-schematic-caption">
          <span {t_attrs(f"DUCOFEX {model_code.upper()} ARCHITECTURAL SCHEMATIC", f"DUCOFEX {model_code.upper()} MİMARİ ŞEMA")}>DUCOFEX {esc(model_code.upper())} ARCHITECTURAL SCHEMATIC</span>
          <span class="dfx-owner-input" {t_attrs(f"[OWNER INPUT: Real {model_code} Photo Pending]", f"[SAHİP GİRİŞİ: Gerçek {model_code} Fotoğrafı Bekleniyor]", f"{prefix}.photo_placeholder")}>[OWNER INPUT: Real {esc(model_code)} Photo Pending]</span>
        </div>
      </div>
    </div>
  </section>

  <section class="dfx-section">
    <div class="dfx-container">
      <span class="dfx-eyebrow" {t_attrs("01 · Engineering Capabilities", "01 · Mühendislik Yetkinlikleri")}>01 · Engineering Capabilities</span>
      <h2 style="margin-block-end: 48px;" {t_attrs(f"Why fabrication teams deploy {model_code}.", f"Üretim ekipleri neden {model_code} tercih ediyor?", f"{prefix}.pillars_h2")}>Why fabrication teams deploy {esc(model_code)}.</h2>
      <div class="dfx-hairline-grid dfx-hairline-grid--3" data-anime-group>
        {"".join(pillar_cells)}
      </div>
    </div>
  </section>

  <section class="dfx-section" id="technical-specifications">
    <div class="dfx-container dfx-split">
      <div class="dfx-split-sticky">
        <span class="dfx-eyebrow" {t_attrs("02 · Technical Specifications", "02 · Teknik Özellikler")}>02 · Technical Specifications</span>
        <h2 {t_attrs(f"{model_code} technical specification sheet.", f"{model_code} teknik şartname tablosu.", f"{prefix}.specs_h2")}>{esc(model_code)} technical specification sheet.</h2>
        <p class="dfx-split-intro" {t_attrs("Verified Ducofex mechanical and control architectures are listed alongside configuration parameters finalized per build revision. Contact our engineering team for revision-locked datasheet values.", "Doğrulanmış Ducofex mekanik ve kontrol mimarileri, üretim revizyonuna göre kesinleştirilen konfigürasyon parametreleriyle birlikte sunulmuştur. Revizyon kilitli teknik föy değerleri için mühendislik ekibimizle iletişime geçin.")}>Verified Ducofex mechanical and control architectures are listed alongside configuration parameters finalized per build revision. Contact our engineering team for revision-locked datasheet values.</p>
        <div class="dfx-actions">
          <a class="dfx-link-arrow" href="{other_href}"><span {t_attrs(other_cta_en, other_cta_tr)}>{esc(other_cta_en)}</span> <span aria-hidden="true">→</span></a>
        </div>
      </div>

      <div tabindex="0" role="region" aria-labelledby="spec-table-caption" class="dfx-table-wrapper">
        <table class="dfx-table">
          <caption id="spec-table-caption" {t_attrs(f"Ducofex {model_code} Hardware & Control Architecture", f"Ducofex {model_code} Donanım ve Kontrol Mimarisi")}>Ducofex {esc(model_code)} Hardware &amp; Control Architecture</caption>
          <thead>
            <tr>
              <th scope="col" {t_attrs("Parameter", "Parametre")}>Parameter</th>
              <th scope="col" {t_attrs(f"{model_code} Specification", f"{model_code} Özelliği")}>{esc(model_code)} Specification</th>
            </tr>
          </thead>
          <tbody>
            {"".join(spec_rows)}
          </tbody>
        </table>
      </div>
    </div>
  </section>

  {faq_html}

  <section class="dfx-section--tight">
    <div class="dfx-container dfx-split">
      <div>
        <h2 {t_attrs(f"Configure {model_code} for your workshop.", f"{model_code} platformunu atölyeniz için yapılandırın.")}>Configure {esc(model_code)} for your workshop.</h2>
      </div>
      <div>
        <p {t_attrs(f"Share your part dimensions, materials, and target lead time to receive a direct {model_code} engineering consultation and commercial quote, or compare both platforms in the catalog.", f"Doğrudan {model_code} mühendislik danışmanlığı ve ticari teklif almak için parça ölçülerinizi, malzeme grubunuzu ve hedef takviminizi paylaşın veya katalogdan her iki platformu karşılaştırın.")}>Share your part dimensions, materials, and target lead time to receive a direct {esc(model_code)} engineering consultation and commercial quote, or compare both platforms in the catalog.</p>
        <div class="dfx-actions">
          <a class="dfx-btn" href="contact-us.html" {t_attrs(f"Request {model_code} Proposal", f"{model_code} Teklifi İste")}>Request {esc(model_code)} Proposal</a>
          <a class="dfx-btn-secondary" href="machines.html" {t_attrs("Return to CNC Machine Catalog", "CNC Makine Kataloğuna Dön")}>Return to CNC Machine Catalog</a>
        </div>
      </div>
    </div>
  </section>
</main>"""

    return head + "\n" + render_header("machines.html") + body + "\n" + render_footer()


def build_gen1() -> str:
    pillars = [
        (
            "Rigid Ball-Screw Motion in a Compact Footprint",
            "Kompakt Gövdede Rijit Vidalı Mil Hareketi",
            "Eliminates belt deflection and lost steps with ball-screw transmission and linear guideway support across axes—bringing repeatable milling confidence to space-constrained workshops.",
            "Eksenlerde vidalı mil aktarımı ve lineer ray-araba yataklama ile kayış esnemesini ve adım kaybını ortadan kaldırır; dar alanlı atölyelere tekrarlanabilir işleme güveni taşır.",
        ),
        (
            "Clean Dual-Acrylic Workshop Containment",
            "Temiz Çift Katmanlı Akrilik Atölye Kabini",
            "Chips and cutting fluid stay sealed inside the inner chamber above a sloped filtration tray while power and control electronics sit isolated between the dual acrylic walls.",
            "Talaş ve kesme sıvısı eğimli filtrasyon tepsisi üzerindeki iç haznede sızdırmaz biçimde tutulurken, güç ve kontrol elektroniği iki akrilik katman arasındaki yalıtılmış boşlukta korunur.",
        ),
        (
            "Supervised Safety & Upgrade Continuity",
            "Gözetimli Güvenlik ve Yükseltme Sürekliliği",
            "Equipped for local-network camera and thermal sensor monitoring alongside cabinet fire-suppression architecture, with seamless operator continuity into Gen-2 as output scales.",
            "Yerel ağ üzerinden kamera ve termal sensör takibi ile dahili kabin yangın söndürme mimarisini birleştirir; üretim hacminiz büyüdüğünde Gen-2’ye doğrudan operatör sürekliliği sağlar.",
        ),
    ]
    specs = [
        ("gen1.spec.working_area", "Working Area (X × Y × Z)", "Çalışma Alanı (X × Y × Z)", "[OWNER INPUT: Gen-1 Working Area Dimensions (mm)]", "[SAHİP GİRİŞİ: Gen-1 Çalışma Alanı Ölçüleri (mm)]"),
        ("gen1.spec.spindle", "Spindle Power & Speed", "Spindle Gücü ve Devir Aralığı", "[OWNER INPUT: Gen-1 Spindle Power (W/kW) & RPM]", "[SAHİP GİRİŞİ: Gen-1 Spindle Gücü (W/kW) ve RPM]"),
        ("gen1.spec.materials", "Supported Materials", "Desteklenen Malzemeler", "[OWNER INPUT: Gen-1 Validated Materials (Polymers, Composites, Woods, Non-Ferrous Metals)]", "[SAHİP GİRİŞİ: Gen-1 Doğrulanmış Malzeme Listesi]"),
        ("gen1.spec.accuracy", "Repeatability / Accuracy", "Tekrarlanabilirlik / Hassasiyet", "[OWNER INPUT: Gen-1 Positional Repeatability (± mm)]", "[SAHİP GİRİŞİ: Gen-1 Konumlama Tekrarlanabilirliği (± mm)]"),
        ("gen1.spec.footprint", "Machine Footprint & Mass", "Dış Boyutlar ve Ağırlık", "[OWNER INPUT: Gen-1 External Footprint (mm) & Total Weight (kg)]", "[SAHİP GİRİŞİ: Gen-1 Dış Ölçüler (mm) ve Ağırlık (kg)]"),
        ("gen1.spec.power", "Power Requirements", "Güç ve Elektrik Gereksinimi", "[OWNER INPUT: Gen-1 Input Voltage, Phase & Amperage]", "[SAHİP GİRİŞİ: Gen-1 Giriş Gerilimi, Faz ve Akım Değeri]"),
        ("gen1.spec.control", "Control System", "Kontrol Sistemi", "GRBL-based motion control firmware architecture — [OWNER INPUT: Final Production Controller Interface]", "GRBL tabanlı hareket kontrol bellenim mimarisi — [SAHİP GİRİŞİ: Nihai Üretim Kontrolcü Arayüzü]"),
        ("gen1.spec.drive", "Axis Drive Mechanics", "Eksen Tahrik Mekaniği", "Ball-screw & linear guideway stages with high-torque stepper drive — [OWNER INPUT: Final NEMA Frame & Screw Pitch]", "Vidalı mil ve lineer ray-araba eksenler, yüksek torklu motor tahriki — [SAHİP GİRİŞİ: Nihai NEMA Sınıfı ve Hatve]"),
        ("gen1.spec.enclosure", "Enclosure, Telemetry & Safety", "Kabin, Telemetri ve Güvenlik", "Dual-layer acrylic containment, sloped chip/coolant filtration tray, local-network camera/thermal sensors & cabinet fire-suppression module", "Çift katmanlı akrilik kabin, eğimli talaş/yağ filtrasyon tepsisi, yerel ağ kamera/sıcaklık sensörleri ve kabin içi yangın söndürme modülü"),
    ]
    faqs = [
        (
            "g1_1",
            "Who is the Ducofex Gen-1 compact workshop CNC system built for?",
            "Ducofex Gen-1 kompakt atölye CNC sistemi kimler için geliştirildi?",
            "Gen-1 is engineered for hardware R&D teams, prototyping studios, university engineering labs, and custom fabrication workshops that need clean, enclosed, ball-screw machining accuracy without dedicating heavy industrial facility infrastructure.",
            "Gen-1; ağır sanayi tesis altyapısına ihtiyaç duymadan temiz, kapalı kabinli ve vidalı mil hassasiyetinde işleme yapmak isteyen donanım Ar-Ge ekipleri, prototip stüdyoları, üniversite laboratuvarları ve özel üretim atölyeleri için geliştirilmiştir.",
        ),
        (
            "g1_2",
            "How do I request a Gen-1 quote and confirm material compatibility?",
            "Gen-1 için nasıl teklif alabilirim ve malzeme uyumluluğunu nasıl doğrulayabilirim?",
            "Reach out through our contact page with your target materials, maximum part envelope, and desired tolerances. Our engineers validate whether Gen-1 matches your cutting loads and issue a tailored configuration proposal.",
            "Hedef malzemelerinizi, maksimum parça boyutlarınızı ve tolerans beklentinizi iletişim sayfamız üzerinden paylaşın. Mühendislerimiz kesme yüklerinizin Gen-1 ile uyumunu doğrulayarak size özel konfigürasyon teklifini iletir.",
        ),
        (
            "g1_3",
            "What happens when our part volume outgrows Gen-1?",
            "Parça üretim hacmimiz Gen-1 kapasitesini aştığında nasıl bir yol izlenir?",
            "Gen-1 is designed as the entry node of the Ducofex CNC ecosystem. Because Gen-2 shares the same control conventions and CAM post-processing workflow, teams add Gen-2 for sustained batch production while keeping Gen-1 running R&D fixtures and one-off prototypes.",
            "Gen-1, Ducofex CNC ekosisteminin başlangıç düğümü olarak tasarlanmıştır. Gen-2 aynı kontrol mantığını ve CAM iş akışını paylaştığı için ekipler seri üretimde Gen-2’yi devreye alırken Gen-1’i Ar-Ge fikstürleri ve tekil prototipler için kullanmaya devam eder.",
        ),
        (
            "g1_4",
            "Can Gen-1 operate cleanly inside shared R&D labs or studio spaces?",
            "Gen-1 paylaşımlı Ar-Ge laboratuvarlarında veya tasarım stüdyolarında temiz şekilde çalışabilir mi?",
            "Yes. The dual-layer acrylic enclosure isolates chips and lubrication mist inside a sloped filtration tray, protects internal electronics from swarf, and integrates local thermal sensors and cabinet fire-suppression architecture for studio-grade housekeeping.",
            "Evet. Çift katmanlı akrilik kabin, talaşı ve yağ buharını eğimli filtrasyon tepsisi üzerinde hapseder, elektronik aksamı talaştan yalıtır; yerel sıcaklık sensörleri ve kabin içi yangın söndürme mimarisiyle stüdyo ortamına uygun temizlik sunar.",
        ),
    ]
    return build_product_page(
        "gen-1.html",
        "Gen-1",
        "Gen-1 Compact Workshop CNC System | Ducofex Industries",
        "Gen-1 Kompakt Atölye CNC Sistemi | Ducofex Industries",
        "Explore Ducofex Gen-1, a compact ball-screw workshop CNC system built for prototyping, custom fabrication, enclosed clean operation, and future scaling.",
        "Prototipleme, özel imalat, temiz çift katmanlı kapalı kabin ve gelecekteki ölçeklenme için geliştirilen kompakt vidalı milli Ducofex Gen-1 CNC sistemi.",
        "Ducofex Gen-1 Compact Workshop CNC System",
        "Platform 01 · Compact Workshop CNC",
        "Platform 01 · Kompakt Atölye CNC",
        "Ducofex Gen-1: Compact workshop CNC machining, built rigid.",
        "Ducofex Gen-1: Rijit mekanik üzerine kurulu kompakt atölye CNC sistemi.",
        "Gen-1 gives R&D workshops, custom fabricators, and product engineering teams an enclosed, ball-screw CNC platform that deploys cleanly today and scales naturally toward Gen-2 production tomorrow.",
        "Gen-1; Ar-Ge atölyelerine, özel imalatçılara ve ürün geliştirme ekiplerine bugün temiz ve hızlı devreye alınan, yarın ise Gen-2 seri üretimine doğal biçimde ölçeklenen vidalı milli kapalı bir CNC platformu sunar.",
        "gen-2.html",
        "Need higher batch throughput? Compare with Gen-2",
        "Daha yüksek seri üretim mi gerekiyor? Gen-2 ile karşılaştırın",
        pillars,
        specs,
        faqs,
    )


def build_gen2() -> str:
    pillars = [
        (
            "Sustained Throughput & Duty-Cycle Stiffness",
            "Sürekli Çıktı ve Yüksek Görev Döngüsü Rijitliği",
            "Engineered for repeatable multi-part runs where structural stiffness, ball-screw backlash control, and linear guideway stability directly govern surface finish and tool life.",
            "Yapısal rijitliğin, vidalı mil boşluk kontrolünün ve lineer kızak kararlılığının yüzey kalitesi ile takım ömrünü doğrudan belirlediği tekrarlanabilir çoklu parça serileri için tasarlandı.",
        ),
        (
            "Continuous Coolant Filtration & Chip Management",
            "Kesintisiz Soğutma Filtrasyonu ve Talaş Yönetimi",
            "Heavy-duty dual-layer containment pairs a sloped chip basin with filtered lubrication recirculation and isolated electronics housing to keep production cells running cleanly.",
            "Ağır hizmet tipi çift katmanlı kabin; eğimli talaş haznesini, filtreli yağlama devirdaim hattını ve yalıtılmış elektronik bölmesini birleştirerek üretim hücrelerini temiz tutar.",
        ),
        (
            "Local-Network Supervision & Commercial Reliability",
            "Yerel Ağ Gözetimi ve Ticari Güvenilirlik",
            "Integrates sealed cabinet environmental sensors, local-network camera supervision, and onboard fire-suppression safety architecture to protect delivery-critical shop schedules.",
            "Sızdırmaz kabin ortam sensörleri, yerel ağ üzerinden kamera gözetimi ve dahili yangın söndürme güvenliği ile termin kritik üretim takvimlerini koruma altına alır.",
        ),
    ]
    specs = [
        ("gen2.spec.working_area", "Working Area (X × Y × Z)", "Çalışma Alanı (X × Y × Z)", "[OWNER INPUT: Gen-2 Working Area Dimensions (mm)]", "[SAHİP GİRİŞİ: Gen-2 Çalışma Alanı Ölçüleri (mm)]"),
        ("gen2.spec.spindle", "Spindle Power & Speed", "Spindle Gücü ve Devir Aralığı", "[OWNER INPUT: Gen-2 Spindle Power (kW) & RPM Range]", "[SAHİP GİRİŞİ: Gen-2 Spindle Gücü (kW) ve RPM Aralığı]"),
        ("gen2.spec.materials", "Supported Materials", "Desteklenen Malzemeler", "[OWNER INPUT: Gen-2 Validated Production Materials List]", "[SAHİP GİRİŞİ: Gen-2 Doğrulanmış Üretim Malzemeleri Listesi]"),
        ("gen2.spec.accuracy", "Repeatability / Accuracy", "Tekrarlanabilirlik / Hassasiyet", "[OWNER INPUT: Gen-2 Positional Repeatability (± mm)]", "[SAHİP GİRİŞİ: Gen-2 Konumlama Tekrarlanabilirliği (± mm)]"),
        ("gen2.spec.footprint", "Machine Footprint & Mass", "Dış Boyutlar ve Ağırlık", "[OWNER INPUT: Gen-2 External Footprint (mm) & Total Weight (kg)]", "[SAHİP GİRİŞİ: Gen-2 Dış Ölçüler (mm) ve Ağırlık (kg)]"),
        ("gen2.spec.power", "Power Requirements", "Güç ve Elektrik Gereksinimi", "[OWNER INPUT: Gen-2 Electrical Supply, Phase & Rated Load]", "[SAHİP GİRİŞİ: Gen-2 Elektrik Beslemesi, Faz ve Nominal Güç]"),
        ("gen2.spec.control", "Control System", "Kontrol Sistemi", "Industrial motion control architecture — [OWNER INPUT: Gen-2 Production Controller & Interface Specs]", "Endüstriyel hareket kontrol mimarisi — [SAHİP GİRİŞİ: Gen-2 Üretim Kontrolcü ve Arayüz Özellikleri]"),
        ("gen2.spec.drive", "Axis Drive Mechanics", "Eksen Tahrik Mekaniği", "Heavy-duty ball-screw & precision linear guideway assemblies; high-torque NEMA 23/34-class drive options — [OWNER INPUT: Final Drive Rating]", "Ağır hizmet vidalı mil ve hassas lineer kızak montajları; yüksek torklu NEMA 23/34 sınıfı tahrik seçenekleri — [SAHİP GİRİŞİ: Nihai Tahrik Değeri]"),
        ("gen2.spec.enclosure", "Enclosure, Telemetry & Safety", "Kabin, Telemetri ve Güvenlik", "Reinforced dual-layer containment, continuous pump-filtered coolant recirculation, local-network camera/sensor telemetry & active fire suppression", "Güçlendirilmiş çift katmanlı kabin, pompa filtreli kesintisiz soğutma devirdaimi, yerel ağ kamera/sensör telemetrisi ve aktif yangın söndürme"),
    ]
    faqs = [
        (
            "g2_1",
            "When should a buyer step directly into Ducofex Gen-2 instead of Gen-1?",
            "Bir alıcı ne zaman Gen-1 yerine doğrudan Ducofex Gen-2 platformuna yönelmelidir?",
            "Step directly into Gen-2 when your shop already has recurring part demand, committed customer delivery windows, longer daily spindle hours, or tougher material-removal targets that benefit from higher structural reserve.",
            "Atölyenizde halihazırda tekrarlayan parça talebi, müşterilere verilmiş kesin teslimat taahhütleri, uzun günlük spindle çalışma saatleri veya daha yüksek yapısal rijitlik gerektiren talaş kaldırma hedefleri varsa doğrudan Gen-2 tercih edilmelidir.",
        ),
        (
            "g2_2",
            "How are Gen-2 commercial quotes and lead times structured?",
            "Gen-2 ticari teklifleri ve teslim süreleri nasıl yapılandırılıyor?",
            "We scope every Gen-2 proposal around your part geometry, cycle-time targets, workholding needs, and facility electrical readiness. Submit your workload brief on our contact page for a direct engineering consultation and build schedule.",
            "Her Gen-2 teklifini parça geometriniz, çevrim süresi hedefleriniz, bağlama ihtiyaçlarınız ve tesis elektrik hazırlığınıza göre kapsamlandırıyoruz. Doğrudan mühendislik görüşmesi ve üretim takvimi için iş yükü özetinizi iletişim sayfamızdan iletebilirsiniz.",
        ),
        (
            "g2_3",
            "How does Gen-2 pair with existing Gen-1 workshop installations?",
            "Gen-2 mevcut Gen-1 atölye kurulumlarıyla nasıl birlikte çalışır?",
            "Teams running Gen-1 can promote validated CAM programs into Gen-2 batch runs while keeping Gen-1 dedicated to prototyping, custom jigs, and zero-interruption R&D iteration.",
            "Gen-1 kullanan ekipler, doğrulanmış CAM programlarını seri üretim için Gen-2’ye aktarırken Gen-1 tezgâhını seri hattı durdurmadan prototipleme, özel aparat ve Ar-Ge iterasyonlarına ayırabilir.",
        ),
        (
            "g2_4",
            "Do you support multi-machine cells, regional distribution, or custom OEM fixtures on Gen-2?",
            "Gen-2 üzerinde çoklu makine hücreleri, bölgesel distribütörlük veya özel OEM fikstür taleplerini destekliyor musunuz?",
            "Yes. We work directly with industrial buyers, OEM fabrication cells, and regional distribution partners to align workholding, telemetry policies, and multi-unit deployment schedules.",
            "Evet. Bağlama çözümlerini, yerel ağ telemetri politikalarını ve çoklu ünite kurulum takvimlerini uyumlu hale getirmek için endüstriyel alıcılar, OEM üretim hücreleri ve bölgesel distribütör adaylarıyla doğrudan çalışıyoruz.",
        ),
    ]
    return build_product_page(
        "gen-2.html",
        "Gen-2",
        "Gen-2 Production CNC Machining System | Ducofex Industries",
        "Gen-2 Endüstriyel Üretim CNC Sistemi | Ducofex Industries",
        "Discover Ducofex Gen-2, a higher-output production CNC platform engineered for repeatable machining, sustained duty cycles, and growing industrial teams.",
        "Tekrarlanabilir işleme, kesintisiz çalışma döngüleri ve büyüyen endüstriyel ekipler için tasarlanan yüksek çıktılı Ducofex Gen-2 üretim CNC platformu.",
        "Ducofex Gen-2 Industrial Production CNC System",
        "Platform 02 · Industrial Production CNC",
        "Platform 02 · Endüstriyel Üretim CNC",
        "Ducofex Gen-2: Higher-output CNC machining for scaling production.",
        "Ducofex Gen-2: Ölçeklenen üretim için yüksek çıktılı CNC işleme sistemi.",
        "Gen-2 is engineered for fabrication businesses and production teams that demand sustained cutting stiffness, repeatable batch tolerances, and continuous enclosed coolant and chip management.",
        "Gen-2; kesintisiz kesme rijitliği, tekrarlanabilir seri üretim toleransları ve sürekli kapalı devre talaş/soğutma yönetimi arayan imalat işletmeleri ile üretim ekipleri için tasarlandı.",
        "gen-1.html",
        "Looking for a compact entry platform? Review Gen-1",
        "Daha kompakt bir başlangıç platformu mu arıyorsunuz? Gen-1’i inceleyin",
        pillars,
        specs,
        faqs,
    )


# ==============================================================================
# 5. PRINTING-3D.HTML
# ==============================================================================
def build_printing_3d() -> str:
    bc_ld = make_breadcrumb_ld([
        (f"{SITE_URL}/", "Home"),
        (f"{SITE_URL}/printing-3d.html", "3D Printing"),
    ])
    head = render_head(
        "printing-3d.html",
        "/printing-3d.html",
        "Industrial 3D Printing & Composites | Ducofex Industries",
        "Endüstriyel 3D Baskı ve Kompozitler | Ducofex Industries",
        "Preview upcoming Ducofex 3D printing services for carbon-reinforced polymers, rapid CNC prototyping support, and engineering-grade additive workflows.",
        "Karbon takviyeli polimerler, hızlı CNC prototipleme desteği ve mühendislik sınıfı katmanlı imalat için yaklaşan Ducofex 3D baskı çözümlerini inceleyin.",
        "website",
        [bc_ld],
    )
    breadcrumbs = render_breadcrumbs([
        ("/", "Home", "Ana Sayfa"),
        ("printing-3d.html", "3D Printing", "3D Baskı"),
    ])

    body = f"""
<main id="main-content">
  {breadcrumbs}
  <section class="dfx-hero">
    <div class="dfx-container dfx-hero-grid">
      <div>
        <span class="dfx-eyebrow" data-anime-hero {t_attrs("Coming Soon · Additive Manufacturing", "Yakında · Katmanlı İmalat", "p3d.eyebrow")}>Coming Soon · Additive Manufacturing</span>
        <h1 id="page-title" tabindex="-1" data-anime-hero {t_attrs("Engineering-grade 3D printing & composite fabrication.", "Mühendislik sınıfı 3D baskı ve kompozit parça üretimi.", "p3d.h1")}>Engineering-grade 3D printing &amp; composite fabrication.</h1>
        <p class="dfx-hero-lead" data-anime-hero {t_attrs("Ducofex is expanding its CNC machining backbone with high-strength polymer and carbon-reinforced additive manufacturing (PETG-CF, ASA, PC-ABS)—bridging rapid airframe ribs, shop fixtures, and hybrid CNC+3D parts.", "Ducofex, CNC işleme omurgasını yüksek mukavemetli polimer ve karbon takviyeli katmanlı imalatla (PETG-CF, ASA, PC-ABS) genişletiyor; hava aracı iç iskelet kaburgaları, atölye fikstürleri ve hibrit CNC+3D parçalar arasında köprü kuruyor.", "p3d.lead")}>Ducofex is expanding its CNC machining backbone with high-strength polymer and carbon-reinforced additive manufacturing (PETG-CF, ASA, PC-ABS)—bridging rapid airframe ribs, shop fixtures, and hybrid CNC+3D parts.</p>
        <div class="dfx-actions" data-anime-hero>
          <a class="dfx-btn" href="contact-us.html" {t_attrs("Inquire About Additive Pilot Runs", "Katmanlı Üretim Ön Talebi Gönder")}>Inquire About Additive Pilot Runs</a>
          <a class="dfx-btn-secondary" href="machines.html" {t_attrs("Explore Active CNC Machines", "Aktif CNC Makinelerini İncele")}>Explore Active CNC Machines</a>
        </div>
      </div>

      <div class="dfx-media-frame" data-anime-hero>
        <svg class="dfx-schematic-svg" viewBox="0 0 560 320" role="img" aria-label="Additive composite layer toolpath schematic">
          <title>Carbon-Reinforced Additive Toolpath Schematic</title>
          <rect class="dfx-draw-path" x="40" y="36" width="480" height="248" fill="none" stroke="currentColor" stroke-opacity="0.22" stroke-width="1"/>
          <polyline class="dfx-draw-path" points="96,232 464,232 440,204 120,204 144,176 416,176 392,148 168,148 280,96" fill="none" stroke="#5E83FF" stroke-width="1.8"/>
          <line class="dfx-draw-path" x1="280" y1="48" x2="280" y2="96" stroke="currentColor" stroke-width="2"/>
          <circle class="dfx-pulse-node" cx="280" cy="96" r="4.5" fill="#5E83FF"/>
        </svg>
        <div class="dfx-schematic-caption">
          <span {t_attrs("STRUCTURAL COMPOSITE ADDITIVE WORKFLOW", "YAPISAL KOMPOZİT KATMANLI İŞ AKIŞI")}>STRUCTURAL COMPOSITE ADDITIVE WORKFLOW</span>
          <span class="dfx-status-tag" {t_attrs("Service Launching Soon", "Hizmet Yakında Açılıyor")}>Service Launching Soon</span>
        </div>
      </div>
    </div>
  </section>

  <section class="dfx-section">
    <div class="dfx-container dfx-split">
      <div class="dfx-split-sticky">
        <span class="dfx-eyebrow" {t_attrs("01 · Upcoming Capabilities", "01 · Yaklaşan Yetkinlikler")}>01 · Upcoming Capabilities</span>
        <h2 {t_attrs("What our additive division is being built to deliver.", "Katmanlı üretim birimimiz neleri sunmak üzere kuruluyor?", "p3d.cap_h2")}>What our additive division is being built to deliver.</h2>
        <p class="dfx-split-intro" {t_attrs("Online automated instant quoting is currently in development and not yet open for self-service checkout. Today, engineering teams can contact us directly to discuss early prototype batches or active CNC platforms.", "Çevrimiçi otomatik fiyatlandırma ve sipariş portalı şu anda geliştirme aşamasındadır. Mühendislik ekipleri erken aşama prototip serileri veya aktif CNC platformlarımız için bizimle doğrudan iletişime geçebilir.")}>Online automated instant quoting is currently in development and not yet open for self-service checkout. Today, engineering teams can contact us directly to discuss early prototype batches or active CNC platforms.</p>
      </div>

      <div class="dfx-ledger" data-anime-group>
        <div class="dfx-ledger-item" data-anime-item>
          <span class="dfx-index">01</span>
          <div>
            <h3 {t_attrs("Technical Polymers & Carbon-Reinforced Filaments", "Teknik Polimerler ve Karbon Takviyeli Filamentler")}>Technical Polymers &amp; Carbon-Reinforced Filaments</h3>
            <p {t_attrs("Focused on structural engineering materials—including PETG-CF, UV-resistant ASA, and heat-stabilized PC-ABS—proven inside our own UAV internal airframe rib and workshop fixture programs.", "Kendi İHA iç iskelet kaburgalarımızda ve atölye aparatlarımızda doğruladığımız PETG-CF, UV dayanımlı ASA ve ısıya dayanıklı PC-ABS gibi yapısal mühendislik malzemelerine odaklanır.")}>Focused on structural engineering materials—including PETG-CF, UV-resistant ASA, and heat-stabilized PC-ABS—proven inside our own UAV internal airframe rib and workshop fixture programs.</p>
          </div>
        </div>
        <div class="dfx-ledger-item" data-anime-item>
          <span class="dfx-index">02</span>
          <div>
            <h3 {t_attrs("Hybrid Additive + CNC Datum Machining", "Hibrit Katmanlı Üretim + CNC Referans İşleme")}>Hybrid Additive + CNC Datum Machining</h3>
            <p {t_attrs("Combine near-net-shape 3D printed composite geometries with precision CNC-milled bearing seats and mounting interfaces across our Gen-1 and Gen-2 platforms.", "Yakın-net-şekilli 3D baskı kompozit geometrileri, Gen-1 ve Gen-2 platformlarımızda hassas CNC ile işlenmiş rulman yatakları ve montaj yüzeyleriyle birleştirin.")}>Combine near-net-shape 3D printed composite geometries with precision CNC-milled bearing seats and mounting interfaces across our Gen-1 and Gen-2 platforms.</p>
          </div>
        </div>
        <div class="dfx-ledger-item" data-anime-item>
          <span class="dfx-index">03</span>
          <div>
            <h3 {t_attrs("Upcoming STL / 3MF / OBJ Quoting Pipeline", "Yaklaşan STL / 3MF / OBJ Otomatik Teklif Hattı")}>Upcoming STL / 3MF / OBJ Quoting Pipeline</h3>
            <p {t_attrs("Our upcoming digital ordering portal will support direct STL, 3MF, and OBJ geometry analysis with Regular, High, and Ultra precision tiers alongside transparent turnaround windows.", "Geliştirilmekte olan dijital sipariş portalımız; STL, 3MF ve OBJ geometri analizini Regular, High ve Ultra hassasiyet kademeleri ve şeffaf termin seçenekleriyle sunacaktır.")}>Our upcoming digital ordering portal will support direct STL, 3MF, and OBJ geometry analysis with Regular, High, and Ultra precision tiers alongside transparent turnaround windows.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="dfx-section--tight">
    <div class="dfx-container dfx-split">
      <div>
        <h2 {t_attrs("Need precision parts or an in-house machine right now?", "Hemen şimdi hassas parça veya kurum içi makine mi gerekiyor?")}>Need precision parts or an in-house machine right now?</h2>
      </div>
      <div>
        <p {t_attrs("Explore our active Gen-1 and Gen-2 CNC platforms, browse our upcoming printable CAD model direction, or send your CAD requirements directly to our engineering desk.", "Aktif Gen-1 ve Gen-2 CNC platformlarımızı inceleyin, yaklaşan basılabilir CAD model vizyonumuza göz atın veya parça gereksinimlerinizi doğrudan mühendislik masamıza iletin.")}>Explore our active Gen-1 and Gen-2 CNC platforms, browse our upcoming printable CAD model direction, or send your CAD requirements directly to our engineering desk.</p>
        <div class="dfx-actions">
          <a class="dfx-btn" href="machines.html" {t_attrs("Review CNC Machine Catalog", "CNC Makine Kataloğunu İncele")}>Review CNC Machine Catalog</a>
          <a class="dfx-btn-secondary" href="printable-models.html" {t_attrs("Preview Printable CAD Models", "Basılabilir CAD Modelleri Gör")}>Preview Printable CAD Models</a>
        </div>
      </div>
    </div>
  </section>
</main>"""
    return head + "\n" + render_header("printing-3d.html") + body + "\n" + render_footer()


# ==============================================================================
# 6. PRINTABLE-MODELS.HTML
# ==============================================================================
def build_printable_models() -> str:
    bc_ld = make_breadcrumb_ld([
        (f"{SITE_URL}/", "Home"),
        (f"{SITE_URL}/printable-models.html", "Printable Models"),
    ])
    head = render_head(
        "printable-models.html",
        "/printable-models.html",
        "Printable 3D CAD Models & Fixtures | Ducofex Industries",
        "Basılabilir 3D CAD Modeller ve Aparatlar | Ducofex",
        "Explore the upcoming Ducofex printable 3D model catalog featuring workshop fixtures, tested mechanical assemblies, and fabrication-ready CAD releases.",
        "Atölye aparatları, test edilmiş mekanik montajlar ve üretime hazır CAD sürümlerini içeren yaklaşan Ducofex basılabilir 3D model kataloğunu keşfedin.",
        "website",
        [bc_ld],
    )
    breadcrumbs = render_breadcrumbs([
        ("/", "Home", "Ana Sayfa"),
        ("printable-models.html", "Printable Models", "Basılabilir Modeller"),
    ])

    body = f"""
<main id="main-content">
  {breadcrumbs}
  <section class="dfx-hero">
    <div class="dfx-container dfx-hero-grid">
      <div>
        <span class="dfx-eyebrow" data-anime-hero {t_attrs("Coming Soon · Digital CAD Releases", "Yakında · Dijital CAD Sürümleri", "models.eyebrow")}>Coming Soon · Digital CAD Releases</span>
        <h1 id="page-title" tabindex="-1" data-anime-hero {t_attrs("Fabrication-validated printable 3D models & workshop fixtures.", "Üretimde doğrulanmış basılabilir 3D modeller ve atölye aparatları.", "models.h1")}>Fabrication-validated printable 3D models &amp; workshop fixtures.</h1>
        <p class="dfx-hero-lead" data-anime-hero {t_attrs("We are curating an engineering-tested catalog of downloadable 3D printable assemblies—spanning CNC workholding jigs, modular workshop organizers, and educational mechanical kits validated on real hardware.", "CNC bağlama aparatları, modüler atölye düzenleyicileri ve gerçek donanım üzerinde doğrulanmış eğitici mekanik kitleri kapsayan, mühendislik testlerinden geçmiş indirilebilir bir 3D model kataloğu hazırlıyoruz.", "models.lead")}>We are curating an engineering-tested catalog of downloadable 3D printable assemblies—spanning CNC workholding jigs, modular workshop organizers, and educational mechanical kits validated on real hardware.</p>
        <div class="dfx-actions" data-anime-hero>
          <a class="dfx-btn" href="contact-us.html" {t_attrs("Request Early Catalog Notification", "Erken Erişim Bildirimi İste")}>Request Early Catalog Notification</a>
          <a class="dfx-btn-secondary" href="machines.html" {t_attrs("Explore CNC Machining Systems", "CNC İşleme Sistemlerini İncele")}>Explore CNC Machining Systems</a>
        </div>
      </div>

      <div class="dfx-media-frame" data-anime-hero>
        <svg class="dfx-schematic-svg" viewBox="0 0 560 320" role="img" aria-label="Parametric CAD fixture wireframe schematic">
          <title>Ducofex Parametric CAD Fixture Wireframe</title>
          <polygon class="dfx-draw-path" points="280,52 444,126 444,228 280,284 116,228 116,126" fill="none" stroke="currentColor" stroke-width="1.5"/>
          <line class="dfx-draw-path" x1="280" y1="52" x2="280" y2="284" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.2"/>
          <line class="dfx-draw-path" x1="116" y1="126" x2="444" y2="228" stroke="#5E83FF" stroke-opacity="0.55" stroke-width="1.2"/>
          <line class="dfx-draw-path" x1="444" y1="126" x2="116" y2="228" stroke="#5E83FF" stroke-opacity="0.55" stroke-width="1.2"/>
          <circle class="dfx-draw-path" cx="280" cy="168" r="42" fill="none" stroke="#5E83FF" stroke-width="1.8"/>
          <circle class="dfx-pulse-node" cx="280" cy="168" r="4.5" fill="#5E83FF"/>
        </svg>
        <div class="dfx-schematic-caption">
          <span {t_attrs("TESTED STEP / 3MF / STL RELEASE PIPELINE", "DOĞRULANMIŞ STEP / 3MF / STL YAYIN HATTI")}>TESTED STEP / 3MF / STL RELEASE PIPELINE</span>
          <span class="dfx-status-tag" {t_attrs("In Preparation", "Hazırlık Aşamasında")}>In Preparation</span>
        </div>
      </div>
    </div>
  </section>

  <section class="dfx-section">
    <div class="dfx-container">
      <span class="dfx-eyebrow" {t_attrs("01 · Planned Release Tracks", "01 · Planlanan Model Kategorileri")}>01 · Planned Release Tracks</span>
      <h2 style="margin-block-end: 48px;" {t_attrs("Every digital release tested for real tolerances before publication.", "Yayınlanmadan önce gerçek toleranslarla test edilen dijital modeller.", "models.tracks_h2")}>Every digital release tested for real tolerances before publication.</h2>

      <div class="dfx-hairline-grid dfx-hairline-grid--3" data-anime-group>
        <article class="dfx-cell" data-anime-item>
          <div>
            <span class="dfx-index">01</span>
            <h3 {t_attrs("CNC Workholding & Shop Fixtures", "CNC Bağlama ve Atölye Aparatları")}>CNC Workholding &amp; Shop Fixtures</h3>
            <p {t_attrs("Low-profile modular clamps, datum stops, sensor brackets, and chip-management accessories tailored for Ducofex Gen-1 and Gen-2 beds.", "Ducofex Gen-1 ve Gen-2 tablaları için optimize edilmiş düşük profilli modüler pabuçlar, referans dayamaları, sensör braketleri ve talaş yönetimi aksesuarları.")}>Low-profile modular clamps, datum stops, sensor brackets, and chip-management accessories tailored for Ducofex Gen-1 and Gen-2 beds.</p>
          </div>
        </article>

        <article class="dfx-cell" data-anime-item>
          <div>
            <span class="dfx-index">02</span>
            <h3 {t_attrs("Mechanical & Kinematics Demonstrators", "Mekanik ve Kinematik Eğitim Kitleri")}>Mechanical &amp; Kinematics Demonstrators</h3>
            <p {t_attrs("Print-in-place and hardware-fastened mechanisms demonstrating planetary reduction, zero-backlash linkages, and structural rib geometry.", "Planet dişli redüksiyonunu, boşluksuz mekanizmaları ve yapısal kaburga geometrisini gösteren montaja hazır mühendislik modelleri.")}>Print-in-place and hardware-fastened mechanisms demonstrating planetary reduction, zero-backlash linkages, and structural rib geometry.</p>
          </div>
        </article>

        <article class="dfx-cell" data-anime-item>
          <div>
            <span class="dfx-index">03</span>
            <h3 {t_attrs("Slicer-Ready Print Profiles", "Dilimleyiciye Hazır Baskı Profilleri")}>Slicer-Ready Print Profiles</h3>
            <p {t_attrs("Documented wall counts, infill orientations, clearance allowances, and recommended polymer grades so parts assemble cleanly on the first print.", "Parçaların ilk baskıda sorunsuz monte edilmesi için belgelenmiş duvar sayıları, dolgu yönleri, tolerans payları ve önerilen polimer sınıfları.")}>Documented wall counts, infill orientations, clearance allowances, and recommended polymer grades so parts assemble cleanly on the first print.</p>
          </div>
        </article>
      </div>
    </div>
  </section>

  <section class="dfx-section--tight">
    <div class="dfx-container dfx-split">
      <div>
        <h2 {t_attrs("Looking for active hardware or custom collaboration?", "Aktif donanım veya özel iş birliği mi arıyorsunuz?")}>Looking for active hardware or custom collaboration?</h2>
      </div>
      <div>
        <p {t_attrs("The public download portal is not live yet. Explore our Gen-1 and Gen-2 CNC platforms, review our upcoming 3D printing services, or contact us with specific fixture requests.", "Açık indirme portalı henüz yayında değildir. Mevcut Gen-1 ve Gen-2 CNC platformlarımızı inceleyebilir, 3D baskı yönümüzü görebilir veya özel aparat talepleriniz için bize yazabilirsiniz.")}>The public download portal is not live yet. Explore our Gen-1 and Gen-2 CNC platforms, review our upcoming 3D printing services, or contact us with specific fixture requests.</p>
        <div class="dfx-actions">
          <a class="dfx-btn" href="machines.html" {t_attrs("Explore CNC Platforms", "CNC Platformlarını İncele")}>Explore CNC Platforms</a>
          <a class="dfx-btn-secondary" href="printing-3d.html" {t_attrs("View 3D Printing Roadmap", "3D Baskı Yol Haritasını Gör")}>View 3D Printing Roadmap</a>
        </div>
      </div>
    </div>
  </section>
</main>"""
    return head + "\n" + render_header("printable-models.html") + body + "\n" + render_footer()


# ==============================================================================
# 7. PARTNERS.HTML
# ==============================================================================
def build_partners() -> str:
    bc_ld = make_breadcrumb_ld([
        (f"{SITE_URL}/", "Home"),
        (f"{SITE_URL}/partners.html", "Partners"),
    ])
    head = render_head(
        "partners.html",
        "/partners.html",
        "Distribution & Strategic Partnerships | Ducofex Industries",
        "Dağıtım ve Stratejik İş Ortaklıkları | Ducofex Industries",
        "Partner with Ducofex Industries across regional CNC distribution, industrial R&D collaboration, tactical UAV systems, and strategic manufacturing pilots.",
        "Bölgesel CNC dağıtımı, endüstriyel Ar-Ge iş birliği, taktik İHA sistemleri ve stratejik üretim pilotları için Ducofex Industries ile ortaklık kurun.",
        "website",
        [bc_ld],
    )
    breadcrumbs = render_breadcrumbs([
        ("/", "Home", "Ana Sayfa"),
        ("partners.html", "Partners", "İş Ortaklıkları"),
    ])

    body = f"""
<main id="main-content">
  {breadcrumbs}
  <section class="dfx-hero">
    <div class="dfx-container dfx-split">
      <div>
        <span class="dfx-eyebrow" data-anime-hero {t_attrs("Strategic Partnerships", "Stratejik İş Ortaklıkları", "partners.eyebrow")}>Strategic Partnerships</span>
        <h1 id="page-title" tabindex="-1" data-anime-hero {t_attrs("Build long-horizon industrial capability with Ducofex.", "Ducofex ile uzun vadeli endüstriyel yetkinlik inşa edin.", "partners.h1")}>Build long-horizon industrial capability with Ducofex.</h1>
      </div>
      <div>
        <p class="dfx-hero-lead" style="margin-block-start: 0;" data-anime-hero {t_attrs("We collaborate directly with regional machinery distributors, composite and CNC supply-chain partners, cultural institutions piloting Edge AI kiosks, and strategic R&D sponsors supporting tactical wildfire-response aviation.", "Bölgesel makine distribütörleri, kompozit ve CNC tedarik zinciri ortakları, Edge AI kiosk pilotları yürüten kültür kurumları ve taktik yangınla mücadele havacılığını destekleyen stratejik Ar-Ge sponsorlarıyla doğrudan çalışıyoruz.", "partners.lead")}>We collaborate directly with regional machinery distributors, composite and CNC supply-chain partners, cultural institutions piloting Edge AI kiosks, and strategic R&amp;D sponsors supporting tactical wildfire-response aviation.</p>
        <div class="dfx-actions" data-anime-hero>
          <a class="dfx-btn" href="contact-us.html" {t_attrs("Initiate a Partnership Discussion", "İş Ortaklığı Görüşmesi Başlat")}>Initiate a Partnership Discussion</a>
          <a class="dfx-btn-secondary" href="about-us.html" {t_attrs("Review R&D Roadmap", "Ar-Ge Yol Haritasını İncele")}>Review R&amp;D Roadmap</a>
        </div>
      </div>
    </div>
  </section>

  <section class="dfx-section">
    <div class="dfx-container">
      <span class="dfx-eyebrow" {t_attrs("01 · Collaboration Tracks", "01 · İş Birliği Modelleri")}>01 · Collaboration Tracks</span>
      <h2 style="margin-block-end: 48px;" {t_attrs("Four structured ways to partner with Ducofex Industries.", "Ducofex Industries ile ortaklık kurmanın dört yapılandırılmış yolu.", "partners.tracks_h2")}>Four structured ways to partner with Ducofex Industries.</h2>

      <div class="dfx-hairline-grid" data-anime-group>
        <article class="dfx-cell dfx-cell--surface" data-anime-item>
          <div>
            <span class="dfx-index">01 · COMMERCIAL DISTRIBUTION</span>
            <h3 {t_attrs("Regional CNC Distributors & Integrators", "Bölgesel CNC Distribütörleri ve Entegratörler")}>Regional CNC Distributors &amp; Integrators</h3>
            <p {t_attrs("Represent Ducofex Gen-1 and Gen-2 CNC platforms in your territory. We prioritize technical resellers capable of advising workshop buyers on workload sizing, installation, and first-article commissioning.", "Ducofex Gen-1 ve Gen-2 CNC platformlarını bölgenizde temsil edin. Atölye alıcılarına iş yükü boyutlandırma, kurulum ve ilk parça devreye alma konusunda rehberlik edebilecek teknik iş ortaklarına öncelik veriyoruz.")}>Represent Ducofex Gen-1 and Gen-2 CNC platforms in your territory. We prioritize technical resellers capable of advising workshop buyers on workload sizing, installation, and first-article commissioning.</p>
          </div>
          <a class="dfx-link-arrow" href="machines.html"><span {t_attrs("Inspect CNC product catalog", "CNC ürün kataloğunu incele")}>Inspect CNC product catalog</span> <span aria-hidden="true">→</span></a>
        </article>

        <article class="dfx-cell dfx-cell--surface" data-anime-item>
          <div>
            <span class="dfx-index">02 · AEROSPACE & FORESTRY R&D</span>
            <h3 {t_attrs("Tactical UAV & Wildfire Suppression Sponsors", "Taktik İHA ve Yangınla Mücadele Ar-Ge Ortakları")}>Tactical UAV &amp; Wildfire Suppression Sponsors</h3>
            <p {t_attrs("Partner on composite airframe manufacturing, avionics and propulsion subsystems, or controlled field validation exercises for our sub-25 kg tilt-rotor UAV-1 and biodegradable Pod-2 suppression system.", "25 kg altı tilt-rotor İHA-1 ve biyobozunur Pod-2 söndürme sistemimiz için kompozit gövde imalatı, aviyonik/itki alt sistemleri veya kontrollü saha validasyon tatbikatlarında teknik ve stratejik paydaş olun.")}>Partner on composite airframe manufacturing, avionics and propulsion subsystems, or controlled field validation exercises for our sub-25 kg tilt-rotor UAV-1 and biodegradable Pod-2 suppression system.</p>
          </div>
          <a class="dfx-link-arrow" href="about-us.html#tactical-aviation"><span {t_attrs("Review UAV technical architecture", "İHA teknik mimarisini incele")}>Review UAV technical architecture</span> <span aria-hidden="true">→</span></a>
        </article>

        <article class="dfx-cell dfx-cell--surface" data-anime-item>
          <div>
            <span class="dfx-index">03 · CULTURAL & EXHIBITION PILOTS</span>
            <h3 {t_attrs("Museums, Book Fairs & Cultural Foundations", "Müzeler, Kültür Fuarları ve Vakıflar")}>Museums, Book Fairs &amp; Cultural Foundations</h3>
            <p {t_attrs("Deploy LokumAI offline Edge AI kiosks for interactive historical exhibitions—co-curating verified literary knowledge graphs and archival portrait restorations with zero cloud latency.", "İnteraktif tarih ve edebiyat sergileri için LokumAI çevrimdışı Edge AI kiosklarını konumlandırın; doğrulanmış bilgi grafiklerini ve arşiv portre restorasyonlarını sıfır bulut bağımlılığıyla ziyaretçilere sunun.")}>Deploy LokumAI offline Edge AI kiosks for interactive historical exhibitions—co-curating verified literary knowledge graphs and archival portrait restorations with zero cloud latency.</p>
          </div>
          <a class="dfx-link-arrow" href="lokumai.html"><span {t_attrs("Explore LokumAI exhibition deployments", "LokumAI sergi kurulumlarını keşfet")}>Explore LokumAI exhibition deployments</span> <span aria-hidden="true">→</span></a>
        </article>

        <article class="dfx-cell dfx-cell--surface" data-anime-item>
          <div>
            <span class="dfx-index">04 · SUPPLY CHAIN & CO-ENGINEERING</span>
            <h3 {t_attrs("Precision Machining, Electronics & Tooling Suppliers", "Hassas İşleme, Elektronik ve Takım Tedarikçileri")}>Precision Machining, Electronics &amp; Tooling Suppliers</h3>
            <p {t_attrs("Collaborate on ball-screw and linear motion assemblies, custom PCB fabrication, high-torque brushless actuation, and industrial composite tooling in Türkiye and abroad.", "Türkiye ve yurt dışında vidalı mil ve lineer hareket grupları, özel PCB üretimi, yüksek torklu fırçasız eyleyiciler ve endüstriyel kompozit kalıplama alanlarında ortak mühendislik geliştirin.")}>Collaborate on ball-screw and linear motion assemblies, custom PCB fabrication, high-torque brushless actuation, and industrial composite tooling in Türkiye and abroad.</p>
          </div>
          <a class="dfx-link-arrow" href="contact-us.html"><span {t_attrs("Connect with engineering procurement", "Mühendislik tedarik ekibiyle iletişime geç")}>Connect with engineering procurement</span> <span aria-hidden="true">→</span></a>
        </article>
      </div>
    </div>
  </section>

  <section class="dfx-section--tight">
    <div class="dfx-container dfx-split">
      <div>
        <h2 {t_attrs("What to include in your initial partnership brief.", "İlk iş ortaklığı mesajınızda nelere yer vermelisiniz?")}>What to include in your initial partnership brief.</h2>
      </div>
      <div>
        <p {t_attrs("Send a concise note to info@ducofex.com outlining your organization, region or sector, the Ducofex division you want to collaborate with, and your target timeline over the next 6 to 18 months.", "Kurumunuzu, faaliyet bölgenizi veya sektörünüzü, iş birliği yapmak istediğiniz Ducofex birimini ve önümüzdeki 6–18 aylık hedef takviminizi özetleyen kısa bir notu info@ducofex.com adresine iletebilirsiniz.")}>Send a concise note to <a href="mailto:info@ducofex.com">info@ducofex.com</a> outlining your organization, region or sector, the Ducofex division you want to collaborate with, and your target timeline over the next 6 to 18 months.</p>
        <div class="dfx-actions">
          <a class="dfx-btn" href="mailto:info@ducofex.com?subject=Ducofex%20Strategic%20Partnership" {t_attrs("Email Partnership Desk", "İş Ortaklığı Masasına E-posta Gönder")}>Email Partnership Desk</a>
          <a class="dfx-btn-secondary" href="contact-us.html" {t_attrs("View All Contact Channels", "Tüm İletişim Kanallarını Gör")}>View All Contact Channels</a>
        </div>
      </div>
    </div>
  </section>
</main>"""
    return head + "\n" + render_header("partners.html") + body + "\n" + render_footer()


# ==============================================================================
# 8. ABOUT-US.HTML
# ==============================================================================
def build_about() -> str:
    bc_ld = make_breadcrumb_ld([
        (f"{SITE_URL}/", "Home"),
        (f"{SITE_URL}/about-us.html", "About"),
    ])
    head = render_head(
        "about-us.html",
        "/about-us.html",
        "About Our Engineering & R&D Vision | Ducofex Industries",
        "Mühendislik Vizyonumuz ve Ar-Ge | Ducofex Industries",
        "Learn how Ducofex Industries unites CNC machining, tactical wildfire-response UAVs, offline cultural AI, and zero-knowledge software under one R&D roof.",
        "Ducofex Industries’in CNC işleme, yangınla mücadele İHA’ları, çevrimdışı kültürel yapay zekâ ve kriptografik yazılımı tek çatıda birleştirmesini görün.",
        "website",
        [bc_ld],
    )
    breadcrumbs = render_breadcrumbs([
        ("/", "Home", "Ana Sayfa"),
        ("about-us.html", "About", "Hakkımızda"),
    ])

    body = f"""
<main id="main-content">
  {breadcrumbs}
  <section class="dfx-hero">
    <div class="dfx-container dfx-split">
      <div>
        <span class="dfx-eyebrow" data-anime-hero {t_attrs("About Ducofex Industries", "Ducofex Industries Hakkında", "about.eyebrow")}>About Ducofex Industries</span>
        <h1 id="page-title" tabindex="-1" data-anime-hero {t_attrs("Polymathic engineering across mechanics, tactical aviation, and AI.", "Mekanik, taktik havacılık ve yapay zekâyı birleştiren polimatik mühendislik.", "about.h1")}>Polymathic engineering across mechanics, tactical aviation, and AI.</h1>
      </div>
      <div>
        <p class="dfx-hero-lead" style="margin-block-start: 0;" data-anime-hero {t_attrs("Headquartered on the Anatolian side of Istanbul (Ataşehir / Ümraniye), Ducofex Industries is a next-generation R&D and manufacturing studio founded on a clear conviction: physical machinery, autonomous flight, edge intelligence, and cryptographic security become dramatically stronger when engineered under one roof.", "İstanbul Anadolu Yakası (Ataşehir / Ümraniye) merkezli Ducofex Industries; fiziksel makine imalatı, otonom havacılık, uç yapay zekâ ve kriptografik güvenliğin tek bir mühendislik çatısı altında geliştirildiğinde çarpan etkisi yarattığı inancıyla kurulmuş yeni nesil bir Ar-Ge ve imalat stüdyosudur.", "about.lead")}>Headquartered on the Anatolian side of Istanbul (Ataşehir / Ümraniye), Ducofex Industries is a next-generation R&amp;D and manufacturing studio founded on a clear conviction: physical machinery, autonomous flight, edge intelligence, and cryptographic security become dramatically stronger when engineered under one roof.</p>
        <div class="dfx-actions" data-anime-hero>
          <a class="dfx-btn" href="machines.html" {t_attrs("Explore Commercial CNC Platforms", "Ticari CNC Platformlarını İncele")}>Explore Commercial CNC Platforms</a>
          <a class="dfx-btn-secondary" href="contact-us.html" {t_attrs("Connect With Our Team", "Ekibimizle İletişime Geçin")}>Connect With Our Team</a>
        </div>
      </div>
    </div>
  </section>

  <section class="dfx-section" id="vision-mission">
    <div class="dfx-container">
      <span class="dfx-eyebrow" {t_attrs("01 · Mission & Vision", "01 · Misyon ve Vizyon")}>01 · Mission &amp; Vision</span>
      <div class="dfx-hairline-grid" data-anime-group>
        <article class="dfx-cell dfx-cell--surface" data-anime-item>
          <div>
            <span class="dfx-index" {t_attrs("OUR MISSION", "MİSYONUMUZ")}>OUR MISSION</span>
            <h2 style="font-size: clamp(1.55rem, 2.4vw, 2.2rem); margin-block-end: 16px;" {t_attrs("Eliminate operational complexity without compromising physical rigor.", "Fiziksel ve mekanik sağlamlıktan ödün vermeden operasyonel karmaşıklığı kaldırmak.", "about.mission_h2")}>Eliminate operational complexity without compromising physical rigor.</h2>
            <p {t_attrs("We build CNC platforms that deploy with clarity while retaining true ball-screw stiffness and enclosed workshop safety—and apply that exact in-house fabrication capability to solve urgent field challenges in early wildfire suppression and offline Edge AI.", "Gerçek vidalı mil rijitliğini ve kapalı kabin güvenliğini korurken yalın biçimde devreye alınan CNC platformları üretiyor; bu kurum içi imalat kabiliyetini erken aşama orman yangını müdahalesi ve çevrimdışı Edge AI gibi kritik saha problemlerini çözmekte kullanıyoruz.", "about.mission_p")}>We build CNC platforms that deploy with clarity while retaining true ball-screw stiffness and enclosed workshop safety—and apply that exact in-house fabrication capability to solve urgent field challenges in early wildfire suppression and offline Edge AI.</p>
          </div>
        </article>

        <article class="dfx-cell dfx-cell--surface" data-anime-item>
          <div>
            <span class="dfx-index" {t_attrs("OUR VISION", "VİZYONUMUZ")}>OUR VISION</span>
            <h2 style="font-size: clamp(1.55rem, 2.4vw, 2.2rem); margin-block-end: 16px;" {t_attrs("Establish a self-reinforcing deep-technology manufacturing house.", "Kendi teknolojisini üreten, çok disiplinli bir ileri mühendislik evi kurmak.", "about.vision_h2")}>Establish a self-reinforcing deep-technology manufacturing house.</h2>
            <p {t_attrs("Our long-term vision unites industrial machine tools, autonomous tactical tilt-rotor aircraft, biodegradable wildfire countermeasures, cultural heritage AI hardware, and memory-safe zero-knowledge software through transparent, build-in-public engineering discipline.", "Uzun vadeli vizyonumuz; endüstriyel takım tezgâhlarını, otonom tilt-rotor hava araçlarını, biyobozunur yangın mühimmatlarını, kültürel miras AI donanımlarını ve bellek güvenli sıfır bilgi yazılımlarını şeffaf mühendislik disipliniyle birleştirmektir.", "about.vision_p")}>Our long-term vision unites industrial machine tools, autonomous tactical tilt-rotor aircraft, biodegradable wildfire countermeasures, cultural heritage AI hardware, and memory-safe zero-knowledge software through transparent, build-in-public engineering discipline.</p>
          </div>
        </article>
      </div>
    </div>
  </section>

  <section class="dfx-section" id="tactical-aviation">
    <div class="dfx-container dfx-split">
      <div>
        <span class="dfx-eyebrow" {t_attrs("02 · Tactical Aviation R&D", "02 · Taktik Havacılık Ar-Ge")}>02 · Tactical Aviation R&amp;D</span>
        <h2 {t_attrs("Autonomous wildfire detection & precision kinetic suppression.", "Otonom erken yangın tespiti ve noktasal kinetik söndürme ekosistemi.", "about.uav_h2")}>Autonomous wildfire detection &amp; precision kinetic suppression.</h2>
        <p class="dfx-split-intro" {t_attrs("Designed to detect forest ignitions while still 2–10 m² in footprint, penetrate thermal updrafts with guided biodegradable darts, and stream live AI firebreak spread simulations to ground brigades.", "Orman yangınlarını henüz 2–10 m² başlangıç aşamasındayken termal olarak tespit etmek, sıcak hava akımlarını güdümlü biyobozunur dartlarla delerek boğmak ve yer ekiplerine canlı AI yayılım haritaları sunmak üzere geliştirilmektedir.")}>Designed to detect forest ignitions while still 2–10 m² in footprint, penetrate thermal updrafts with guided biodegradable darts, and stream live AI firebreak spread simulations to ground brigades.</p>
        <div class="dfx-media-frame" style="margin-block-start: 32px;">
          {svg_uav_schematic()}
          <div class="dfx-schematic-caption">
            <span {t_attrs("UAV-1 DUAL TILT-ROTOR (<25 KG SHGM İHA1 CLASS)", "İHA-1 ÇİFT TİLT-ROTOR (<25 KG SHGM İHA1 SINIFI)")}>UAV-1 DUAL TILT-ROTOR (&lt;25 KG SHGM İHA1 CLASS)</span>
            <span class="dfx-status-tag" {t_attrs("Target Design Envelope", "Hedef Tasarım Parametreleri")}>Target Design Envelope</span>
          </div>
        </div>
      </div>

      <div class="dfx-ledger" data-anime-group>
        <div class="dfx-ledger-item" data-anime-item>
          <span class="dfx-index">UAV-1</span>
          <div>
            <h3 {t_attrs("Dual-Motor Tactical Tilt-Rotor VTOL", "Çift Motorlu Taktik Tilt-Rotor VTOL")}>Dual-Motor Tactical Tilt-Rotor VTOL</h3>
            <p {t_attrs("Eliminates quad-plane dead weight by vectoring two wingtip brushless rotors (26–28 inch folding carbon propellers) via zero-backlash CNC aluminum bearing housings with IP67 ash-sealed silicone bellows and oleo-pneumatic CNC landing struts. Target R&D design parameters: <25 kg MTOW, 2×2 m zero-runway VTOL, 110–135 km/h cruise, 60–90 km operational radius, and 90–120 min endurance.", "Quad-plane tasarımlarındaki ölü motor ağırlığını ortadan kaldırarak kanat uçlarındaki iki fırçasız rotoru boşluksuz CNC alüminyum yataklar, IP67 kül korumalı silikon körükler ve havalı-yağlı CNC iniş takımlarıyla yönlendirir. Hedef Ar-Ge tasarım parametreleri: <25 kg MTOW, 2×2 m pistsiz kalkış, 110–135 km/s seyir hızı, 60–90 km yarıçap ve 90–120 dk havada kalış.")}>Eliminates quad-plane dead weight by vectoring two wingtip brushless rotors (26–28 inch folding carbon propellers) via zero-backlash CNC aluminum bearing housings with IP67 ash-sealed silicone bellows and oleo-pneumatic CNC landing struts. Target R&amp;D design parameters: &lt;25 kg MTOW, 2×2 m zero-runway VTOL, 110–135 km/h cruise, 60–90 km operational radius, and 90–120 min endurance.</p>
          </div>
        </div>

        <div class="dfx-ledger-item" data-anime-item>
          <span class="dfx-index">UAV-2</span>
          <div>
            <h3 {t_attrs("Heavy-Lift Canyon Hexacopter & <90s Cartridge Sortie", "Ağır Yük Kanyon Heksakopteri ve <90 sn Kaset Sortisi")}>Heavy-Lift Canyon Hexacopter &amp; &lt;90s Cartridge Sortie</h3>
            <p {t_attrs("Redundant 6-rotor carbon-fiber platform engineered for steep canyon hover and vertical precision release, supported by pre-loaded pogo-pin composite magazines and rail-mounted battery trays targeting sub-90-second ground turnaround.", "Sarp kanyon tabanlarında asılı kalma ve dikey hassas müdahale için yedekli 6 motorlu karbon fiber mimari; pogo-pin arayüzlü ön yüklü kompozit kaset magazin ve raylı batarya çekmecesiyle 90 saniye altı sorti dönüşü hedefler.")}>Redundant 6-rotor carbon-fiber platform engineered for steep canyon hover and vertical precision release, supported by pre-loaded pogo-pin composite magazines and rail-mounted battery trays targeting sub-90-second ground turnaround.</p>
          </div>
        </div>

        <div class="dfx-ledger-item" data-anime-item>
          <span class="dfx-index">PODS</span>
          <div>
            <h3 {t_attrs("Pod-1 Dropsonde, Pod-2 Kinetic Dart & LoRa Mesh AI", "Pod-1 Dropsonde, Pod-2 Kinetik Dart ve LoRa Mesh AI")}>Pod-1 Dropsonde, Pod-2 Kinetic Dart &amp; LoRa Mesh AI</h3>
            <p {t_attrs("Pod-1 deploys micro-parachute 868 MHz LoRa microclimate stations relayed airborne out of deep canyons. Pod-2 pairs a biodegradable PHA/kraft airframe and 5.5V 5F supercapacitor power (zero lithium-battery drop hazard) with IR thermal canard guidance and F-500 / hydrogel extinguishing payloads—feeding 15-min, 1-hr, and 3-hr AI firebreak simulations.", "Pod-1 kanyon içinden havadaki röle İHA üzerinden veri aktaran 868 MHz LoRa mikroklima istasyonları bırakır. Pod-2; doğada çözünen biyopolimer gövde ve 5.5V 5F süperkapasitör (sıfır lityum pil riski) ile IR termal güdüm ve F-500 / hidrojel söndürücüyü birleştirir; 15 dk, 1 saat ve 3 saatlik AI yangın yayılım simülasyonlarını besler.")}>Pod-1 deploys micro-parachute 868 MHz LoRa microclimate stations relayed airborne out of deep canyons. Pod-2 pairs a biodegradable PHA/kraft airframe and 5.5V 5F supercapacitor power (zero lithium-battery drop hazard) with IR thermal canard guidance and F-500 / hydrogel extinguishing payloads—feeding 15-min, 1-hr, and 3-hr AI firebreak simulations.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="dfx-section" id="cryptography-software">
    <div class="dfx-container dfx-split">
      <div class="dfx-split-sticky">
        <span class="dfx-eyebrow" {t_attrs("03 · Software & Leadership", "03 · Yazılım ve Kurucu Ekip")}>03 · Software &amp; Leadership</span>
        <h2 {t_attrs("Memory-safe cryptography and hands-on founding leadership.", "Bellek güvenli kriptografi ve sahada üreten kurucu ekip.", "about.team_h2")}>Memory-safe cryptography and hands-on founding leadership.</h2>
        <p class="dfx-split-intro" {t_attrs("Alongside CNC hardware and LokumAI, our software group develops Ducoshare: end-to-end encrypted P2P transfer built on Rust, C++, WebRTC, Libsodium, and zero-knowledge authorization.", "CNC donanımı ve LokumAI’nin yanı sıra yazılım grubumuz; Rust, C++, WebRTC, Libsodium ve sıfır bilgi ispatı (ZKP) tabanlı uçtan uca şifreli P2P paylaşım altyapısı Ducoshare’i geliştirmektedir.")}>Alongside CNC hardware and LokumAI, our software group develops Ducoshare: end-to-end encrypted P2P transfer built on Rust, C++, WebRTC, Libsodium, and zero-knowledge authorization.</p>
      </div>

      <div class="dfx-hairline-grid dfx-hairline-grid--3" data-anime-group>
        <article class="dfx-cell" data-anime-item>
          <div>
            <span class="dfx-index" {t_attrs("CO-FOUNDER", "KURUCU ORTAK")}>CO-FOUNDER</span>
            <h3 {t_attrs("Kayra Yılmaz", "Kayra Yılmaz", "about.founder_1_name")}>Kayra Yılmaz</h3>
            <p {t_attrs("Systems Engineering, Software Architecture & Tactical UAV Design", "Sistem Mühendisliği, Yazılım Mimarisi ve Taktik İHA Tasarımı", "about.founder_1_role")}>Systems Engineering, Software Architecture &amp; Tactical UAV Design</p>
          </div>
        </article>
        <article class="dfx-cell" data-anime-item>
          <div>
            <span class="dfx-index" {t_attrs("CO-FOUNDER", "KURUCU ORTAK")}>CO-FOUNDER</span>
            <h3 {t_attrs("Ahmet Karaoğlan", "Ahmet Karaoğlan", "about.founder_2_name")}>Ahmet Karaoğlan</h3>
            <p {t_attrs("Mechanical Engineering, Additive Manufacturing & Supply Chain", "Mekanik Tasarım, 3D Katmanlı İmalat ve Tedarik Zinciri", "about.founder_2_role")}>Mechanical Engineering, Additive Manufacturing &amp; Supply Chain</p>
          </div>
        </article>
        <article class="dfx-cell" data-anime-item>
          <div>
            <span class="dfx-index" {t_attrs("CO-FOUNDER", "KURUCU ORTAK")}>CO-FOUNDER</span>
            <h3 {t_attrs("Efe Yavuz", "Efe Yavuz", "about.founder_3_name")}>Efe Yavuz</h3>
            <p {t_attrs("Investment Strategy, Operations & Field Logistics", "Yatırım Stratejisi, Operasyon ve Saha Lojistiği", "about.founder_3_role")}>Investment Strategy, Operations &amp; Field Logistics</p>
          </div>
        </article>
      </div>
    </div>
  </section>

  <section class="dfx-section" id="roadmap">
    <div class="dfx-container">
      <span class="dfx-eyebrow" {t_attrs("04 · Multi-Year R&D Roadmap", "04 · Çok Yıllı Ar-Ge Yol Haritası")}>04 · Multi-Year R&amp;D Roadmap</span>
      <h2 style="margin-block-end: 48px;" {t_attrs("Disciplined execution milestones from workshop to airspace.", "Atölyeden hava sahasına disiplinli uygulama adımları.", "about.roadmap_h2")}>Disciplined execution milestones from workshop to airspace.</h2>

      <div class="dfx-hairline-grid dfx-hairline-grid--4" data-anime-group>
        <article class="dfx-cell" data-anime-item>
          <div>
            <span class="dfx-index">PHASE 01 · 2027 Q3–Q4</span>
            <h3 {t_attrs("Workshop & Edge Field Pilots", "Atölye ve Edge AI Saha Kurulumları")}>Workshop &amp; Edge Field Pilots</h3>
            <p {t_attrs("CNC workshop scaling, LokumAI cultural exhibition kiosk deployments, and Pod-1 dropsonde & Pod-2 kinetic dart mechanical drop testing.", "CNC atölye altyapısının ölçeklenmesi, LokumAI fuar/müze kiosk saha kurulumları ve Pod-1 ile Pod-2 serbest düşüş mekanik testleri.")}>CNC workshop scaling, LokumAI cultural exhibition kiosk deployments, and Pod-1 dropsonde &amp; Pod-2 kinetic dart mechanical drop testing.</p>
          </div>
        </article>

        <article class="dfx-cell" data-anime-item>
          <div>
            <span class="dfx-index">PHASE 02 · 2028 Q1–Q2</span>
            <h3 {t_attrs("1:1 Tilt-Rotor Integration", "1:1 Tilt-Rotor İmalat ve Geçiş Testleri")}>1:1 Tilt-Rotor Integration</h3>
            <p {t_attrs("Full-scale PETG-CF rib and carbon-composite UAV-1 airframe fabrication, oleo-pneumatic gear integration, hover-to-cruise flight tests, and SHGM İHA1 registration.", "PETG-CF iç iskelet ve karbon kompozit kabuklu 1:1 İHA-1 imalatı, amortisörlü iniş takımı entegrasyonu, dikeyden yataya geçiş uçuş testleri ve SHGM İHA1 tescili.")}>Full-scale PETG-CF rib and carbon-composite UAV-1 airframe fabrication, oleo-pneumatic gear integration, hover-to-cruise flight tests, and SHGM İHA1 registration.</p>
          </div>
        </article>

        <article class="dfx-cell" data-anime-item>
          <div>
            <span class="dfx-index">PHASE 03 · 2028 Q2–Q4</span>
            <h3 {t_attrs("Controlled Fire Validation", "Kontrollü Yangın Saha Validasyonu")}>Controlled Fire Validation</h3>
            <p {t_attrs("Live controlled-burn suppression trials, canyon airborne LoRa mesh telemetry verification, night thermal patrols, and real-time AI firebreak spread demonstrations.", "Kontrollü yangın tatbikatı saha doğrulamaları, kanyon içi havadan LoRa mesh telemetri testleri, gece termal devriyeleri ve canlı AI emniyet şeridi simülasyonları.")}>Live controlled-burn suppression trials, canyon airborne LoRa mesh telemetry verification, night thermal patrols, and real-time AI firebreak spread demonstrations.</p>
          </div>
        </article>

        <article class="dfx-cell" data-anime-item>
          <div>
            <span class="dfx-index">PHASE 04 · 2029+</span>
            <h3 {t_attrs("Multi-UAV Mesh Autonomy", "Çoklu İHA Sürü Otonomisi")}>Multi-UAV Mesh Autonomy</h3>
            <p {t_attrs("Coordinated MANET mesh multi-aircraft swarm operations and heavy-class NATO-standard Pod-3 aerial dispenser integration.", "MANET mesh tabanlı koordineli çoklu İHA sürü operasyonları ve ağır sınıf standart Pod-3 hava dispenseri entegrasyonları.")}>Coordinated MANET mesh multi-aircraft swarm operations and heavy-class NATO-standard Pod-3 aerial dispenser integration.</p>
          </div>
        </article>
      </div>
    </div>
  </section>
</main>"""
    return head + "\n" + render_header("about-us.html") + body + "\n" + render_footer()


# ==============================================================================
# 9. CONTACT-US.HTML
# ==============================================================================
def build_contact() -> str:
    bc_ld = make_breadcrumb_ld([
        (f"{SITE_URL}/", "Home"),
        (f"{SITE_URL}/contact-us.html", "Contact"),
    ])
    head = render_head(
        "contact-us.html",
        "/contact-us.html",
        "Contact Sales, Quotes & Engineering | Ducofex Industries",
        "Teklif, Satış ve Mühendislik İletişim | Ducofex Industries",
        "Contact Ducofex Industries directly for Gen-1 and Gen-2 CNC machine quotes, workload fit consultations, distribution inquiries, and R&D collaborations.",
        "Gen-1 ve Gen-2 CNC makine teklifleri, iş yükü uygunluk danışmanlığı, distribütörlük başvuruları ve Ar-Ge iş birlikleri için Ducofex ile iletişime geçin.",
        "website",
        [bc_ld],
    )
    breadcrumbs = render_breadcrumbs([
        ("/", "Home", "Ana Sayfa"),
        ("contact-us.html", "Contact", "İletişim"),
    ])

    body = f"""
<main id="main-content">
  {breadcrumbs}
  <section class="dfx-hero">
    <div class="dfx-container dfx-split">
      <div>
        <span class="dfx-eyebrow" data-anime-hero {t_attrs("Direct Engineering Contact", "Doğrudan Mühendislik İletişimi", "contact.eyebrow")}>Direct Engineering Contact</span>
        <h1 id="page-title" tabindex="-1" data-anime-hero {t_attrs("Contact Ducofex Industries for quotes and collaborations.", "Teklif ve iş birlikleri için Ducofex Industries ile iletişime geçin.", "contact.h1")}>Contact Ducofex Industries for quotes and collaborations.</h1>
      </div>
      <div>
        <p class="dfx-hero-lead" style="margin-block-start: 0;" data-anime-hero {t_attrs("Every inquiry goes straight to our Istanbul engineering and operations team. Reach out for Gen-1 and Gen-2 CNC machine proposals, regional distribution, LokumAI exhibition pilots, or R&D partnerships.", "Her başvuru doğrudan İstanbul’daki mühendislik ve operasyon ekibimize ulaşır. Gen-1 ve Gen-2 CNC makine teklifleri, bölgesel distribütörlük, LokumAI sergi pilotları veya Ar-Ge ortaklıkları için bize yazın.", "contact.lead")}>Every inquiry goes straight to our Istanbul engineering and operations team. Reach out for Gen-1 and Gen-2 CNC machine proposals, regional distribution, LokumAI exhibition pilots, or R&amp;D partnerships.</p>
        <div class="dfx-actions" data-anime-hero>
          <a class="dfx-btn" href="mailto:info@ducofex.com?subject=Ducofex%20Engineering%20Inquiry" {t_attrs("Email info@ducofex.com", "info@ducofex.com Adresine Yazın")}>Email info@ducofex.com</a>
          <a class="dfx-btn-secondary" href="machines.html" {t_attrs("Compare CNC Platforms First", "Önce CNC Platformlarını Karşılaştır")}>Compare CNC Platforms First</a>
        </div>
      </div>
    </div>
  </section>

  <section class="dfx-section">
    <div class="dfx-container">
      <span class="dfx-eyebrow" {t_attrs("01 · Inquiry Routing", "01 · Başvuru Kanalları")}>01 · Inquiry Routing</span>
      <h2 style="margin-block-end: 48px;" {t_attrs("Direct inquiry desks by topic.", "Konuya göre doğrudan iletişim masaları.", "contact.routing_h2")}>Direct inquiry desks by topic.</h2>

      <div class="dfx-hairline-grid dfx-hairline-grid--3" data-anime-group>
        <article class="dfx-cell dfx-cell--surface" data-anime-item>
          <div>
            <span class="dfx-index" {t_attrs("01 · CNC SALES & QUOTES", "01 · CNC SATIŞ VE TEKLİF")}>01 · CNC SALES &amp; QUOTES</span>
            <h3 {t_attrs("Gen-1 & Gen-2 Machine Proposals", "Gen-1 ve Gen-2 Makine Teklifleri")}>Gen-1 &amp; Gen-2 Machine Proposals</h3>
            <p {t_attrs("Include your target materials, maximum part envelope, expected weekly runtime, and workshop electrical/space constraints.", "İşleyeceğiniz malzemeleri, maksimum parça boyutlarını, haftalık çalışma süresini ve atölye alan/elektrik koşullarınızı belirtin.")}>Include your target materials, maximum part envelope, expected weekly runtime, and workshop electrical/space constraints.</p>
          </div>
          <a class="dfx-link-arrow" href="mailto:info@ducofex.com?subject=CNC%20Machine%20Quote%20Request"><span>info@ducofex.com</span> <span aria-hidden="true">→</span></a>
        </article>

        <article class="dfx-cell dfx-cell--surface" data-anime-item>
          <div>
            <span class="dfx-index" {t_attrs("02 · DISTRIBUTION & PARTNERS", "02 · DAĞITIM VE ORTAKLIK")}>02 · DISTRIBUTION &amp; PARTNERS</span>
            <h3 {t_attrs("Distributors, OEMs & R&D Sponsors", "Distribütörler, OEM ve Ar-Ge Sponsorları")}>Distributors, OEMs &amp; R&amp;D Sponsors</h3>
            <p {t_attrs("Share your territory, customer profile, or technical collaboration interest across CNC platforms and tactical UAV subsystems.", "Bölgenizi, müşteri profilinizi veya CNC platformları ile taktik İHA alt sistemlerindeki teknik iş birliği odağınızı paylaşın.")}>Share your territory, customer profile, or technical collaboration interest across CNC platforms and tactical UAV subsystems.</p>
          </div>
          <a class="dfx-link-arrow" href="mailto:info@ducofex.com?subject=Ducofex%20Partnership%20Inquiry"><span>info@ducofex.com</span> <span aria-hidden="true">→</span></a>
        </article>

        <article class="dfx-cell dfx-cell--surface" data-anime-item>
          <div>
            <span class="dfx-index" {t_attrs("03 · EDGE AI & ADDITIVE PILOTS", "03 · EDGE AI VE 3D PİLOTLAR")}>03 · EDGE AI &amp; ADDITIVE PILOTS</span>
            <h3 {t_attrs("LokumAI Kiosks & 3D Printing", "LokumAI Kioskları ve 3D Baskı")}>LokumAI Kiosks &amp; 3D Printing</h3>
            <p {t_attrs("For museums, cultural fairs, and engineering teams planning exhibition installations or composite additive pilot runs.", "Sergi kurulumları veya kompozit katmanlı imalat pilot çalışmaları planlayan müzeler, kültür fuarları ve mühendislik ekipleri için.")}>For museums, cultural fairs, and engineering teams planning exhibition installations or composite additive pilot runs.</p>
          </div>
          <a class="dfx-link-arrow" href="mailto:info@ducofex.com?subject=LokumAI%20and%20Additive%20Inquiry"><span>info@ducofex.com</span> <span aria-hidden="true">→</span></a>
        </article>
      </div>
    </div>
  </section>

  <section class="dfx-section" id="channels-directory">
    <div class="dfx-container dfx-split">
      <div class="dfx-split-sticky">
        <span class="dfx-eyebrow" {t_attrs("02 · Official Channels & Location", "02 · Resmi Kanallar ve Konum")}>02 · Official Channels &amp; Location</span>
        <h2 {t_attrs("Verified communication & social directory.", "Doğrulanmış iletişim ve sosyal medya dizini.", "contact.dir_h2")}>Verified communication &amp; social directory.</h2>
        <p class="dfx-split-intro" {t_attrs("We follow a build-in-public engineering culture on video and social platforms while keeping commercial quotes direct via official email.", "Video ve sosyal platformlarda şeffaf mühendislik paylaşımları yaparken, tüm ticari teklifleri resmi e-posta kanalımız üzerinden doğrudan yürütüyoruz.")}>We follow a build-in-public engineering culture on video and social platforms while keeping commercial quotes direct via official email.</p>
      </div>

      <div tabindex="0" role="region" aria-labelledby="channels-caption" class="dfx-table-wrapper">
        <table class="dfx-table">
          <caption id="channels-caption" {t_attrs("Ducofex Industries Official Contact & Social Channels", "Ducofex Industries Resmi İletişim ve Sosyal Kanalları")}>Ducofex Industries Official Contact &amp; Social Channels</caption>
          <thead>
            <tr>
              <th scope="col" {t_attrs("Channel", "Kanal")}>Channel</th>
              <th scope="col" {t_attrs("Official Handle / Status", "Resmi Adres / Durum")}>Official Handle / Status</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <th scope="row" {t_attrs("Official Email", "Resmi E-posta")}>Official Email</th>
              <td data-col-label="Email"><a href="mailto:info@ducofex.com" data-global-social="email">info@ducofex.com</a></td>
            </tr>
            <tr>
              <th scope="row">YouTube</th>
              <td data-col-label="YouTube"><a href="https://www.youtube.com/@Ducofex" target="_blank" rel="noopener" data-global-social="youtube">https://www.youtube.com/@Ducofex</a></td>
            </tr>
            <tr>
              <th scope="row">Instagram</th>
              <td data-col-label="Instagram"><a href="https://www.instagram.com/ducofex" target="_blank" rel="noopener" data-global-social="instagram">https://www.instagram.com/ducofex</a></td>
            </tr>
            <tr>
              <th scope="row">LinkedIn</th>
              <td data-col-label="LinkedIn"><span class="dfx-owner-input" {t_attrs("[OWNER INPUT: Official LinkedIn Company URL]", "[SAHİP GİRİŞİ: Resmi LinkedIn Şirket Bağlantısı]", "contact.social.linkedin")}>[OWNER INPUT: Official LinkedIn Company URL]</span></td>
            </tr>
            <tr>
              <th scope="row">X (Twitter)</th>
              <td data-col-label="X"><span class="dfx-owner-input" {t_attrs("[OWNER INPUT: Official X / Twitter Profile URL]", "[SAHİP GİRİŞİ: Resmi X / Twitter Profil Bağlantısı]", "contact.social.x")}>[OWNER INPUT: Official X / Twitter Profile URL]</span></td>
            </tr>
            <tr>
              <th scope="row">GitHub</th>
              <td data-col-label="GitHub"><span class="dfx-owner-input" {t_attrs("[OWNER INPUT: Official GitHub Organization URL]", "[SAHİP GİRİŞİ: Resmi GitHub Organizasyon Bağlantısı]", "contact.social.github")}>[OWNER INPUT: Official GitHub Organization URL]</span></td>
            </tr>
            <tr>
              <th scope="row" {t_attrs("Phone / WhatsApp", "Telefon / WhatsApp")}>Phone / WhatsApp</th>
              <td data-col-label="Phone"><span class="dfx-owner-input" {t_attrs("[OWNER INPUT: Official Business Phone Number]", "[SAHİP GİRİŞİ: Resmi Kurumsal Telefon Numarası]", "contact.phone")}>[OWNER INPUT: Official Business Phone Number]</span></td>
            </tr>
            <tr>
              <th scope="row" {t_attrs("R&D Base", "Ar-Ge Merkezi")}>R&amp;D Base</th>
              <td data-col-label="Location"><span {t_attrs("Ataşehir / Ümraniye, Istanbul, Türkiye — ", "Ataşehir / Ümraniye, İstanbul, Türkiye — ")}>Ataşehir / Ümraniye, Istanbul, Türkiye — </span><span class="dfx-owner-input" {t_attrs("[OWNER INPUT: Street Address for Public Visitors]", "[SAHİP GİRİŞİ: Ziyaretçi Açık Sokak Adresi]", "contact.address")}>[OWNER INPUT: Street Address for Public Visitors]</span></td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>
</main>"""
    return head + "\n" + render_header("contact-us.html") + body + "\n" + render_footer()


# ==============================================================================
# 10. LOKUMAI.HTML
# ==============================================================================
def build_lokumai() -> str:
    bc_ld = make_breadcrumb_ld([
        (f"{SITE_URL}/", "Home"),
        (f"{SITE_URL}/lokumai.html", "LokumAI"),
    ])
    head = render_head(
        "lokumai.html",
        "/lokumai.html",
        "LokumAI Offline Cultural Edge AI Kiosk | Ducofex R&D",
        "LokumAI Çevrimdışı Kültürel Yapay Zekâ | Ducofex Ar-Ge",
        "Preview LokumAI by Ducofex Industries: a 100% offline interactive Edge AI kiosk bringing historical literary figures into real-time museum dialogue.",
        "Ducofex Industries imzalı LokumAI’yi inceleyin: tarihi edebi şahsiyetleri müze ve fuarlarda gerçek zamanlı söyleşiye taşıyan %100 çevrimdışı Edge AI.",
        "website",
        [bc_ld],
    )
    breadcrumbs = render_breadcrumbs([
        ("/", "Home", "Ana Sayfa"),
        ("lokumai.html", "LokumAI", "LokumAI"),
    ])

    body = f"""
<main id="main-content">
  {breadcrumbs}
  <section class="dfx-hero">
    <div class="dfx-container dfx-hero-grid">
      <div>
        <span class="dfx-eyebrow" data-anime-hero {t_attrs("Coming Soon · Offline Edge AI Kiosk", "Yakında · Çevrimdışı Edge AI Kiosku", "lokum.eyebrow")}>Coming Soon · Offline Edge AI Kiosk</span>
        <h1 id="page-title" tabindex="-1" data-anime-hero {t_attrs("LokumAI: Real-time cultural heritage dialogue, 100% offline.", "LokumAI: %100 çevrimdışı, gerçek zamanlı dijital miras söyleşi sistemi.", "lokum.h1")}>LokumAI: Real-time cultural heritage dialogue, 100% offline.</h1>
        <p class="dfx-hero-lead" data-anime-hero {t_attrs("Engineered for museums, book fairs, and cultural exhibitions, LokumAI (Lokum-f architecture) brings historical writers and literary figures into live, two-way spoken conversation on a single self-contained Edge AI workstation—with zero cloud or Wi-Fi dependency.", "Müzeler, kitap fuarları ve kültür sergileri için geliştirilen LokumAI (Lokum-f mimarisi), tarihi şahsiyetleri ve edebi karakterleri bulut veya Wi-Fi bağımlılığı olmadan tek kutu yerel Edge AI iş istasyonu üzerinde ziyaretçilerle canlı, iki yönlü sesli söyleşiye taşır.", "lokum.lead")}>Engineered for museums, book fairs, and cultural exhibitions, LokumAI (Lokum-f architecture) brings historical writers and literary figures into live, two-way spoken conversation on a single self-contained Edge AI workstation—with zero cloud or Wi-Fi dependency.</p>
        <div class="dfx-actions" data-anime-hero>
          <a class="dfx-btn" href="contact-us.html" {t_attrs("Inquire About Exhibition Pilots", "Fuar ve Müze Pilot Kurulumu Sor")}>Inquire About Exhibition Pilots</a>
          <a class="dfx-btn-secondary" href="machines.html" {t_attrs("Explore Active CNC Hardware", "Aktif CNC Donanımlarını İncele")}>Explore Active CNC Hardware</a>
        </div>
      </div>

      <div class="dfx-media-frame" data-anime-hero>
        <svg class="dfx-schematic-svg" viewBox="0 0 560 320" role="img" aria-label="LokumAI offline Edge AI audio and portrait pipeline schematic">
          <title>LokumAI Single-Box Offline Edge AI Pipeline</title>
          <rect class="dfx-draw-path" x="48" y="48" width="132" height="224" fill="none" stroke="currentColor" stroke-width="1.5"/>
          <rect class="dfx-draw-path" x="214" y="48" width="132" height="224" fill="none" stroke="#5E83FF" stroke-width="1.8"/>
          <rect class="dfx-draw-path" x="380" y="48" width="132" height="224" fill="none" stroke="currentColor" stroke-width="1.5"/>
          <line class="dfx-draw-path" x1="180" y1="160" x2="214" y2="160" stroke="#5E83FF" stroke-width="1.6"/>
          <line class="dfx-draw-path" x1="346" y1="160" x2="380" y2="160" stroke="#5E83FF" stroke-width="1.6"/>
          <circle class="dfx-pulse-node" cx="114" cy="160" r="5" fill="#5E83FF"/>
          <circle class="dfx-pulse-node" cx="280" cy="160" r="5" fill="#5E83FF"/>
          <circle class="dfx-pulse-node" cx="446" cy="160" r="5" fill="#5E83FF"/>
        </svg>
        <div class="dfx-schematic-caption">
          <span {t_attrs("STT + GRAPHRAG 70B LLM + 60 FPS PORTRAIT ENGINE", "STT + GRAPHRAG 70B LLM + 60 FPS PORTRE MOTORU")}>STT + GRAPHRAG 70B LLM + 60 FPS PORTRAIT ENGINE</span>
          <span class="dfx-status-tag" {t_attrs("Field Pilots · 2027", "Saha Pilotları · 2027")}>Field Pilots · 2027</span>
        </div>
      </div>
    </div>
  </section>

  <section class="dfx-section">
    <div class="dfx-container dfx-split">
      <div class="dfx-split-sticky">
        <span class="dfx-eyebrow" {t_attrs("01 · System Architecture", "01 · Sistem Mimarisi")}>01 · System Architecture</span>
        <h2 {t_attrs("Authentic historical presence without synthetic AI slop.", "Yapay sentetik avatarlar yerine otantik tarihsel gerçekçilik.", "lokum.arch_h2")}>Authentic historical presence without synthetic AI slop.</h2>
        <p class="dfx-split-intro" {t_attrs("Crowded exhibition halls regularly suffer unstable venue Wi-Fi and acoustic noise. LokumAI runs its entire speech, knowledge-graph, and 60 FPS visual pipeline locally on unified-memory Apple Silicon hardware.", "Kalabalık fuar ve sergi salonlarında kablosuz ağ kesintileri ve akustik gürültü kaçınılmazdır. LokumAI; ses, bilgi grafiği ve 60 FPS görüntü hattının tamamını birleşik bellekli yerel donanım üzerinde %100 çevrimdışı çalıştırır.")}>Crowded exhibition halls regularly suffer unstable venue Wi-Fi and acoustic noise. LokumAI runs its entire speech, knowledge-graph, and 60 FPS visual pipeline locally on unified-memory Apple Silicon hardware.</p>
      </div>

      <div class="dfx-ledger" data-anime-group>
        <div class="dfx-ledger-item" data-anime-item>
          <span class="dfx-index">01</span>
          <div>
            <h3 {t_attrs("Emotion-Aware Speech & Verified GraphRAG Memory", "Duygu Duyarlı Konuşma Algılama ve Doğrulanmış GraphRAG")}>Emotion-Aware Speech &amp; Verified GraphRAG Memory</h3>
            <p {t_attrs("Local neural speech-to-text analyzes visitor tone and phrasing while GraphRAG grounds every response in curated historical corpora and literary works—preventing anachronistic hallucinations.", "Yerel sinirsel konuşma tanıma ziyaretçinin ses tonunu analiz ederken, GraphRAG tabanlı doğrulanmış edebi ve tarihsel bilgi grafiği anakronik halüsinasyonları engelleyerek döneme sadık yanıtlar üretir.")}>Local neural speech-to-text analyzes visitor tone and phrasing while GraphRAG grounds every response in curated historical corpora and literary works—preventing anachronistic hallucinations.</p>
          </div>
        </div>

        <div class="dfx-ledger-item" data-anime-item>
          <span class="dfx-index">02</span>
          <div>
            <h3 {t_attrs("60 FPS Restored Archival Portraits (Uncanny-Valley Safe)", "60 FPS Restore Edilmiş Arşiv Portreleri")}>60 FPS Restored Archival Portraits (Uncanny-Valley Safe)</h3>
            <p {t_attrs("Instead of cartoonish 3D avatars, LokumAI restores authentic archival photographs and oil portraits into natural 60 FPS live video with subtle gaze dynamics and realistic conversational cadence.", "Yapay duran sentetik 3D karakterler yerine orijinal tarihi fotoğrafları ve portreleri restore ederek doğal göz mikro-hareketleri ve gerçekçi düşünme paylarıyla 60 FPS canlı yayına dönüştürür.")}>Instead of cartoonish 3D avatars, LokumAI restores authentic archival photographs and oil portraits into natural 60 FPS live video with subtle gaze dynamics and realistic conversational cadence.</p>
          </div>
        </div>

        <div class="dfx-ledger-item" data-anime-item>
          <span class="dfx-index">03</span>
          <div>
            <h3 {t_attrs("Single-Box Offline Edge Appliance & Control Center", "Tek Kutu Çevrimdışı Donanım ve Kontrol Merkezi")}>Single-Box Offline Edge Appliance &amp; Control Center</h3>
            <p {t_attrs("Runs a local 70B-class language model, voice synthesis, and Metal-accelerated portrait rendering inside one silent enclosure with dedicated HDMI Clean Feed output and curator telemetry controls.", "70B sınıfı yerel dil modelini, ses sentezini ve Metal hızlandırmalı portre motorunu HDMI Clean Feed çıkışlı ve küratör telemetri panelli tek bir sessiz donanım kutusunda birleştirir.")}>Runs a local 70B-class language model, voice synthesis, and Metal-accelerated portrait rendering inside one silent enclosure with dedicated HDMI Clean Feed output and curator telemetry controls.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="dfx-section--tight">
    <div class="dfx-container dfx-split">
      <div>
        <h2 {t_attrs("Plan a cultural pilot or explore current Ducofex hardware.", "Kültürel bir pilot kurulum planlayın veya mevcut CNC sistemlerimizi inceleyin.")}>Plan a cultural pilot or explore current Ducofex hardware.</h2>
      </div>
      <div>
        <p {t_attrs("LokumAI is currently scheduled for upcoming cultural fair and museum pilot deployments rather than public software download. Contact our R&D desk for institutional demonstrations, or visit our CNC catalog for active fabrication hardware.", "LokumAI şu anda genel yazılım indirmesine açık bir ürün değil; müze ve kültür fuarı saha pilotları için geliştirilen bir sistemdir. Kurumsal gösterimler için Ar-Ge masamızla iletişime geçebilir veya aktif üretim donanımlarımız için CNC kataloğumuzu ziyaret edebilirsiniz.")}>LokumAI is currently scheduled for upcoming cultural fair and museum pilot deployments rather than public software download. Contact our R&amp;D desk for institutional demonstrations, or visit our CNC catalog for active fabrication hardware.</p>
        <div class="dfx-actions">
          <a class="dfx-btn" href="partners.html" {t_attrs("Explore Institutional Partnerships", "Kurumsal İş Ortaklıklarını İncele")}>Explore Institutional Partnerships</a>
          <a class="dfx-btn-secondary" href="machines.html" {t_attrs("View CNC Machine Catalog", "CNC Makine Kataloğunu Gör")}>View CNC Machine Catalog</a>
        </div>
      </div>
    </div>
  </section>
</main>"""
    return head + "\n" + render_header("lokumai.html") + body + "\n" + render_footer()


def main() -> None:
    pages = {
        "index.html": build_index(),
        "machines.html": build_machines(),
        "gen-1.html": build_gen1(),
        "gen-2.html": build_gen2(),
        "printing-3d.html": build_printing_3d(),
        "printable-models.html": build_printable_models(),
        "partners.html": build_partners(),
        "about-us.html": build_about(),
        "contact-us.html": build_contact(),
        "lokumai.html": build_lokumai(),
    }

    for name, content in pages.items():
        path = OUT_DIR / name
        path.write_text(content, encoding="utf-8")
        print(f"Wrote {path} ({len(content):,} bytes)")


if __name__ == "__main__":
    main()
