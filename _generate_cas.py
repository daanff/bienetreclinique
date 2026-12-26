#!/usr/bin/env python3
"""Generate French and English health guides."""
import json
from pathlib import Path

ROOT = Path(__file__).parent

CASES = [
    {
        "slug_fr": "cou-epaules",
        "slug_en": "neck-shoulder-pain",
        "icon": "fa-user-injured",
        "title_fr": "Douleurs cervico-scapulaires",
        "title_en": "Neck and shoulder pain",
        "lead_fr": "Raideurs et douleurs au cou, aux épaules ou entre les omoplates.",
        "lead_en": "Stiffness and pain in the neck, shoulders or between the shoulder blades.",
        "symptoms_fr": [
            "Raideur au cou au réveil ou en fin de journée",
            "Douleur entre les omoplates ou vers la nuque",
            "Limitation des mouvements de rotation ou d'inclinaison",
            "Céphalées tensionnelles associées",
            "Engourdissements légers des bras (à évaluer médicalement si persistants)",
        ],
        "symptoms_en": [
            "Morning or end-of-day neck stiffness",
            "Pain between the shoulder blades or at the base of the neck",
            "Limited rotation or side bending",
            "Associated tension headaches",
            "Mild arm numbness (seek medical evaluation if persistent)",
        ],
        "questions_fr": "Quels mouvements ou activités changent la douleur ? Avez-vous remarqué des fourmillements ou des engourdissements dans un bras ?",
        "questions_en": "Which movements or activities change the pain? Have you noticed tingling or numbness in either arm?",
    },
    {
        "slug_fr": "mal-de-dos",
        "slug_en": "back-pain",
        "icon": "fa-bone",
        "title_fr": "Mal de dos",
        "title_en": "Back pain",
        "lead_fr": "Douleurs et raideurs dans le bas du dos.",
        "lead_en": "Pain and stiffness in the lower back.",
        "symptoms_fr": [
            "Douleur lombaire aiguë ou chronique",
            "Raideur en se levant ou après position assise prolongée",
            "Tension paravertébrale",
            "Difficulté à rester debout longtemps",
            "Douleur irradiant parfois vers la hanche",
        ],
        "symptoms_en": [
            "Acute or chronic lower back pain",
            "Stiffness when standing up or after prolonged sitting",
            "Paravertebral muscle tension",
            "Difficulty standing for long periods",
            "Pain sometimes radiating to the hip",
        ],
        "questions_fr": "Depuis quand avez-vous mal ? Quelles positions ou activités changent la douleur, et quelles tâches quotidiennes sont touchées ?",
        "questions_en": "When did the pain start? Which positions or activities change it, and which daily tasks are affected?",
    },
    {
        "slug_fr": "sciatique",
        "slug_en": "sciatica",
        "icon": "fa-walking",
        "title_fr": "Sciatique",
        "title_en": "Sciatica",
        "lead_fr": "Douleur qui peut partir du bas du dos ou de la fesse et descendre dans la jambe.",
        "lead_en": "Pain that can start in the lower back or buttock and travel down the leg.",
        "symptoms_fr": [
            "Douleur partant du bas du dos ou de la fesse",
            "Irradiation le long de la cuisse, parfois jusqu'au pied",
            "Fourmillements ou engourdissements dans la jambe",
            "Aggravation à la marche, à la position assise ou en se penchant",
            "Raideur lombaire associée",
        ],
        "symptoms_en": [
            "Pain starting in the lower back or buttock",
            "Radiation along the thigh, sometimes to the foot",
            "Tingling or numbness in the leg",
            "Worse with walking, sitting or bending",
            "Associated lower back stiffness",
        ],
        "questions_fr": "Jusqu’où descend la douleur ? Avez-vous remarqué des fourmillements, une perte de sensibilité ou une faiblesse dans la jambe ?",
        "questions_en": "How far down does the pain travel? Have you noticed tingling, numbness or weakness in the leg?",
    },
    {
        "slug_fr": "insomnie",
        "slug_en": "insomnia",
        "icon": "fa-moon",
        "title_fr": "Insomnie",
        "title_en": "Insomnia",
        "lead_fr": "Difficulté à s’endormir, réveils nocturnes ou sommeil peu réparateur.",
        "lead_en": "Difficulty falling asleep, waking during the night or waking unrefreshed.",
        "symptoms_fr": [
            "Endormissement difficile ou prolongé",
            "Réveils fréquents en milieu de nuit",
            "Sommeil léger ou agité",
            "Fatigue au réveil malgré des heures au lit",
            "Irritabilité ou difficulté de concentration le jour",
        ],
        "symptoms_en": [
            "Prolonged difficulty falling asleep",
            "Frequent middle-of-the-night waking",
            "Light or restless sleep",
            "Fatigue on waking despite time in bed",
            "Daytime irritability or poor concentration",
        ],
        "questions_fr": "À quelle fréquence ces difficultés surviennent-elles ? Comment votre sommeil affecte-t-il votre énergie ou votre concentration le jour ?",
        "questions_en": "How often do these difficulties occur? How does your sleep affect your energy or concentration during the day?",
    },
    {
        "slug_fr": "stress-anxiete",
        "slug_en": "stress-anxiety",
        "icon": "fa-spa",
        "title_fr": "Stress et anxiété",
        "title_en": "Stress and anxiety",
        "lead_fr": "Tensions, agitation ou difficultés de sommeil qui peuvent accompagner le stress ou l’anxiété.",
        "lead_en": "Tension, restlessness or sleep difficulties that can accompany stress or anxiety.",
        "symptoms_fr": [
            "Tension musculaire généralisée",
            "Difficulté à se détendre ou à lâcher prise",
            "Sommeil perturbé",
            "Irritabilité, rumination ou sentiment d'oppression",
            "Fatigue malgré le repos",
        ],
        "symptoms_en": [
            "Generalized muscle tension",
            "Difficulty relaxing or unwinding",
            "Disrupted sleep",
            "Irritability, rumination or feeling of pressure",
            "Fatigue despite rest",
        ],
        "questions_fr": "Dans quelles situations les symptômes apparaissent-ils ? Quel effet ont-ils sur votre sommeil, votre concentration ou vos activités ?",
        "questions_en": "When do the symptoms occur? How do they affect your sleep, concentration or daily activities?",
    },
    {
        "slug_fr": "migraine",
        "slug_en": "migraine",
        "icon": "fa-head-side-virus",
        "title_fr": "Migraines",
        "title_en": "Migraines",
        "lead_fr": "Maux de tête récurrents, parfois accompagnés de nausées ou d’une sensibilité à la lumière ou au bruit.",
        "lead_en": "Recurring headaches, sometimes with nausea or sensitivity to light or sound.",
        "symptoms_fr": [
            "Douleur pulsatile ou lancinante",
            "Sensibilité à la lumière ou au bruit",
            "Nausées parfois associées",
            "Douleur unilatérale ou localisée",
            "Aura visuelle chez certaines personnes",
        ],
        "symptoms_en": [
            "Pulsating or stabbing pain",
            "Sensitivity to light or sound",
            "Sometimes associated nausea",
            "One-sided or localized pain",
            "Visual aura in some individuals",
        ],
        "questions_fr": "À quelle fréquence les épisodes surviennent-ils et combien de temps durent-ils ? Quels autres symptômes remarquez-vous pendant les épisodes ?",
        "questions_en": "How often do episodes occur and how long do they last? What other symptoms do you notice during an episode?",
    },
]


def header_fr(base: str, active_cas: bool = False, lang_href: str = "../en/cases/", fr_href: str = "../cas/") -> str:
    cas_cls = ' class="nav-book"' if active_cas else ""
    return f"""    <header class="site-header" id="top">
        <div class="container header-inner">
            <nav class="navbar">
                <a href="{base}" class="logo" aria-label="Clinique Bien-Être Acupuncture et Massage">
                    <span class="logo-line"><span class="logo-clinique">Clinique</span><span class="logo-brand"> Bien-Être</span></span>
                    <span class="logo-line logo-line--sub">Acupuncture et Massage</span>
                </a>
                <button class="mobile-menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="site-nav"><i class="fas fa-bars"></i></button>
                <ul class="nav-links" id="site-nav">
                    <li><a href="{base}">Accueil</a></li>
                    <li><a href="{base}#services">Services</a></li>
                    <li><a href="{base}#about">Philosophie</a></li>
                    <li><a href="{base}#book">Réserver</a></li>
                    <li><a href="{base}cas/"{cas_cls}>Fiches santé</a></li>
                    <li><a href="{base}#faq">FAQ</a></li>
                    <li><a href="{base}#contact">Contact</a></li>
                    <li class="lang-switch">
                        <a href="{fr_href}" class="active" hreflang="fr" lang="fr">FR</a>
                        <span aria-hidden="true">|</span>
                        <a href="{lang_href}" hreflang="en" lang="en">EN</a>
                    </li>
                </ul>
                <a href="{base}#book" class="btn btn-sm nav-cta">Réserver</a>
            </nav>
        </div>
    </header>"""


def header_en(base: str, lang_href: str = "../../cas/", en_href: str = "../cases/") -> str:
    return f"""    <header class="site-header" id="top">
        <div class="container header-inner">
            <nav class="navbar">
                <a href="{base}en.html" class="logo" aria-label="Clinique Bien-Être Acupuncture et Massage">
                    <span class="logo-line"><span class="logo-clinique">Clinique</span><span class="logo-brand"> Bien-Être</span></span>
                    <span class="logo-line logo-line--sub">Acupuncture et Massage</span>
                </a>
                <button class="mobile-menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="site-nav"><i class="fas fa-bars"></i></button>
                <ul class="nav-links" id="site-nav">
                    <li><a href="{base}en.html">Home</a></li>
                    <li><a href="{base}en.html#services">Services</a></li>
                    <li><a href="{base}en.html#about">Philosophy</a></li>
                    <li><a href="{base}en.html#book">Book</a></li>
                    <li><a href="{base}en/cases/" class="nav-book">Health guides</a></li>
                    <li><a href="{base}en.html#faq">FAQ</a></li>
                    <li><a href="{base}en.html#contact">Contact</a></li>
                    <li class="lang-switch">
                        <a href="{lang_href}" hreflang="fr" lang="fr">FR</a>
                        <span aria-hidden="true">|</span>
                        <a href="{en_href}" class="active" hreflang="en" lang="en">EN</a>
                    </li>
                </ul>
                <a href="{base}en.html#book" class="btn btn-sm nav-cta">Book</a>
            </nav>
        </div>
    </header>"""


FOOTER_JS = """
    <script>
        (function () {
            const header = document.querySelector('.site-header');
            if (header) {
                const onScroll = () => header.classList.toggle('is-scrolled', window.scrollY > 24);
                window.addEventListener('scroll', onScroll, { passive: true });
                onScroll();
            }
            const btn = document.querySelector('.mobile-menu-btn');
            const nav = document.querySelector('.nav-links');
            if (btn && nav) {
                btn.addEventListener('click', () => {
                    const open = nav.classList.toggle('active');
                    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
                });
                nav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
                    nav.classList.remove('active');
                    btn.setAttribute('aria-expanded', 'false');
                }));
            }
        })();
    </script>
</body>
</html>
"""


def case_json_ld(case: dict, lang: str) -> str:
    fr = lang == "fr"
    title = case["title_fr"] if fr else case["title_en"]
    lead = case["lead_fr"] if fr else case["lead_en"]
    slug = case["slug_fr"] if fr else case["slug_en"]
    base = "https://bienetreclinique.ca/cas" if fr else "https://bienetreclinique.ca/en/cases"
    url = f"{base}/{slug}.html"
    alt_url = f"https://bienetreclinique.ca/en/cases/{case['slug_en']}.html" if fr else f"https://bienetreclinique.ca/cas/{case['slug_fr']}.html"
    hub_name = "Fiches santé" if fr else "Health guides"
    hub_url = "https://bienetreclinique.ca/cas/" if fr else "https://bienetreclinique.ca/en/cases/"
    home = "https://bienetreclinique.ca/" if fr else "https://bienetreclinique.ca/en.html"
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "MedicalWebPage",
                "@id": f"{url}#webpage",
                "url": url,
                "name": title,
                "description": lead,
                "inLanguage": "fr-CA" if fr else "en-CA",
                "isPartOf": {"@id": "https://bienetreclinique.ca/#website"},
                "about": {"@type": "MedicalCondition", "name": title},
                "publisher": {"@id": "https://bienetreclinique.ca/#clinic"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Accueil" if fr else "Home", "item": home},
                    {"@type": "ListItem", "position": 2, "name": hub_name, "item": hub_url},
                    {"@type": "ListItem", "position": 3, "name": title, "item": url},
                ],
            },
        ],
    }
    return f'    <script type="application/ld+json">\n{json.dumps(data, ensure_ascii=False, indent=2)}\n    </script>'


def hub_json_ld(lang: str) -> str:
    fr = lang == "fr"
    base = "https://bienetreclinique.ca/cas/" if fr else "https://bienetreclinique.ca/en/cases/"
    items = []
    for i, c in enumerate(CASES, 1):
        slug = c["slug_fr"] if fr else c["slug_en"]
        items.append({
            "@type": "ListItem",
            "position": i,
            "name": c["title_fr"] if fr else c["title_en"],
            "url": f"{base.rstrip('/')}/{slug}.html",
        })
    data = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "Fiches santé" if fr else "Health guides",
        "url": base,
        "itemListElement": items,
    }
    return f'    <script type="application/ld+json">\n{json.dumps(data, ensure_ascii=False, indent=2)}\n    </script>'


def practitioner(fr: bool) -> str:
    if fr:
        return "Caixia Yun, acupunctrice — Membre de l’Ordre des acupuncteurs du Québec (OAQ)"
    return "Caixia Yun, Acupuncturist — Member of the Ordre des acupuncteurs du Québec (OAQ)"


def render_case(case: dict, lang: str) -> str:
    fr = lang == "fr"
    if fr:
        css = "../css/"
        base = "../"
        hub = "../cas/"
        slug = case["slug_fr"]
        en_link = f"../en/cases/{case['slug_en']}.html"
        title = case["title_fr"]
        lead = case["lead_fr"]
        symptoms = case["symptoms_fr"]
        questions = case["questions_fr"]
        home = "../"
        meta_desc = f"{title} — symptômes courants et questions à aborder en consultation."
        canonical = f"https://bienetreclinique.ca/cas/{slug}.html"
        alt_en = f'<link rel="alternate" hreflang="en-CA" href="https://bienetreclinique.ca/en/cases/{case["slug_en"]}.html">'
        lbl_sym = "Manifestations courantes"
        lbl_app = "À discuter en consultation"
        lbl_disc = "Les informations présentées sont à titre informatif et ne remplacent pas l'avis d'un professionnel de la santé."
        breadcrumb = f'<a href="{home}">Accueil</a> · <a href="{hub}">Fiches santé</a> · {title}'
        hdr = header_fr(base, True, f"../en/cases/{case['slug_en']}.html", f"{case['slug_fr']}.html")
        lang_attr = "fr"
    else:
        css = "../../css/"
        base = "../../"
        hub = "../cases/"
        slug = case["slug_en"]
        en_link = ""
        title = case["title_en"]
        lead = case["lead_en"]
        symptoms = case["symptoms_en"]
        questions = case["questions_en"]
        home = "../../en.html"
        meta_desc = f"{title} — common symptoms and questions to discuss at a consultation."
        canonical = f"https://bienetreclinique.ca/en/cases/{slug}.html"
        alt_en = f'<link rel="alternate" hreflang="fr-CA" href="https://bienetreclinique.ca/cas/{case["slug_fr"]}.html">'
        lbl_sym = "Common signs"
        lbl_app = "Topics to discuss at your consultation"
        lbl_disc = "This information is for educational purposes only and does not replace advice from a healthcare professional."
        breadcrumb = f'<a href="{home}">Home</a> · <a href="{hub}">Health guides</a> · {title}'
        hdr = header_en(base, f"../../cas/{case['slug_fr']}.html", f"{case['slug_en']}.html")
        lang_attr = "en"

    sym_li = "\n".join(f"                    <li>{s}</li>" for s in symptoms)
    skip = "Aller au contenu principal" if fr else "Skip to main content"
    json_ld = case_json_ld(case, lang)
    fr_canonical = f"https://bienetreclinique.ca/cas/{case['slug_fr']}.html"
    en_canonical = f"https://bienetreclinique.ca/en/cases/{case['slug_en']}.html"

    return f"""<!DOCTYPE html>
<html lang="{lang_attr}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} | Clinique Bien-Être — Brossard</title>
    <meta name="description" content="{meta_desc}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{canonical}">
    <link rel="alternate" hreflang="fr-CA" href="{fr_canonical}">
    <link rel="alternate" hreflang="en-CA" href="{en_canonical}">
    <link rel="alternate" hreflang="x-default" href="{fr_canonical}">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css" media="print" onload="this.media='all'">
    <noscript><link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css"></noscript>
    <link rel="stylesheet" href="{css}site.css">
    <link rel="stylesheet" href="{css}cas.css">
{json_ld}
</head>
<body>
    <a class="skip-link" href="#main">{skip}</a>
{hdr}
    <section class="case-hero" id="main">
        <div class="container">
            <p class="breadcrumb">{breadcrumb}</p>
            <h1>{title}</h1>
            <p class="case-lead">{lead}</p>
        </div>
    </section>

    <section class="case-body">
        <div class="container case-reading">
            <div class="case-main">
                <h2>{lbl_sym}</h2>
                <ul>
{sym_li}
                </ul>
                <h2>{lbl_app}</h2>
                <p>{questions}</p>
                <p class="case-disclaimer">{lbl_disc}</p>
            </div>
        </div>
    </section>

    <footer>
        <div class="container">
            <div class="copyright">
                <p>{practitioner(fr)}</p>
                <p><a class="policy-link" href="{'../confidentialite.html' if fr else '../../privacy.html'}">{'Politique de confidentialité' if fr else 'Privacy policy'}</a></p>
                <p>&copy; 2026 Clinique Bien-Être Acupuncture et Massage. {'Tous droits réservés.' if fr else 'All rights reserved.'}</p>
            </div>
        </div>
    </footer>
{FOOTER_JS}"""


def render_hub(lang: str) -> str:
    fr = lang == "fr"
    cards = []
    for c in CASES:
        if fr:
            href = f"{c['slug_fr']}.html"
            title = c["title_fr"]
            lead = c["lead_fr"]
            read = "En savoir plus"
        else:
            href = f"{c['slug_en']}.html"
            title = c["title_en"]
            lead = c["lead_en"]
            read = "Learn more"
        cards.append(f"""            <a href="{href}" class="cas-hub-card">
                <i class="fas {c['icon']}"></i>
                <h2>{title}</h2>
                <p>{lead}</p>
                <span class="cas-link">{read} →</span>
            </a>""")
    grid = "\n".join(cards)

    if fr:
        css = "../css/"
        hdr = header_fr("../", True)
        title = "Fiches santé"
        lead = "Ces fiches présentent des symptômes courants et des questions que vous pouvez aborder lors d’une consultation."
        canonical = "https://bienetreclinique.ca/cas/"
        alt_en = "https://bienetreclinique.ca/en/cases/"
        lang_attr = "fr"
        skip = "Aller au contenu principal"
    else:
        css = "../../css/"
        hdr = header_en("../../")
        title = "Health guides"
        lead = "These guides describe common symptoms and questions you can discuss at a consultation."
        canonical = "https://bienetreclinique.ca/en/cases/"
        alt_en = "https://bienetreclinique.ca/cas/"
        lang_attr = "en"
        skip = "Skip to main content"

    json_ld = hub_json_ld(lang)

    return f"""<!DOCTYPE html>
<html lang="{lang_attr}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} | Clinique Bien-Être — Brossard</title>
    <meta name="description" content="{lead}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{canonical}">
    <link rel="alternate" hreflang="fr-CA" href="https://bienetreclinique.ca/cas/">
    <link rel="alternate" hreflang="en-CA" href="https://bienetreclinique.ca/en/cases/">
    <link rel="alternate" hreflang="x-default" href="https://bienetreclinique.ca/cas/">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css" media="print" onload="this.media='all'">
    <noscript><link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css"></noscript>
    <link rel="stylesheet" href="{css}site.css">
    <link rel="stylesheet" href="{css}cas.css">
{json_ld}
</head>
<body>
    <a class="skip-link" href="#main">{skip}</a>
{hdr}
    <section class="case-hero" id="main">
        <div class="container">
            <h1>{title}</h1>
            <p class="case-lead">{lead}</p>
        </div>
    </section>
    <section class="case-body" style="padding-top:48px;">
        <div class="container">
            <div class="cas-hub-grid">
{grid}
            </div>
        </div>
    </section>
    <footer>
        <div class="container">
            <div class="copyright">
                <p>{practitioner(fr)}</p>
                <p><a class="policy-link" href="{'../confidentialite.html' if fr else '../../privacy.html'}">{'Politique de confidentialité' if fr else 'Privacy policy'}</a></p>
                <p>&copy; 2026 Clinique Bien-Être Acupuncture et Massage.</p>
            </div>
        </div>
    </footer>
{FOOTER_JS}"""


def main():
    (ROOT / "cas").mkdir(exist_ok=True)
    (ROOT / "en" / "cases").mkdir(parents=True, exist_ok=True)
    (ROOT / "cas" / "index.html").write_text(render_hub("fr"), encoding="utf-8")
    (ROOT / "en" / "cases" / "index.html").write_text(render_hub("en"), encoding="utf-8")
    for c in CASES:
        (ROOT / "cas" / f"{c['slug_fr']}.html").write_text(render_case(c, "fr"), encoding="utf-8")
        (ROOT / "en" / "cases" / f"{c['slug_en']}.html").write_text(render_case(c, "en"), encoding="utf-8")
    print("Generated", len(CASES) * 2 + 2, "pages")


if __name__ == "__main__":
    main()
