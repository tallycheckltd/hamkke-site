"""Build hamk.ke from the design source (reports/website-brainstorm/mockups) and add the SEO.

    python3 tools/build.py

Copies the pages and only the media they use, strips mockup labels, rewrites links to clean URLs (/product),
and adds to every page: title, description, canonical, hreflang, Open Graph and Twitter cards, theme colour and
JSON-LD (Organization, WebSite, SoftwareApplication, BreadcrumbList, FAQPage where the page shows FAQs).
Writes sitemap.xml, robots.txt and llms.txt.
"""
import glob
import html
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.expanduser("~/Hamkke-Workspace/reports/website-brainstorm/mockups")
SUN = os.path.join(SRC, "sunset")
SITE = "https://hamk.ke"
UPDATED = "2026-12-18"

PAGES = {
    "index.html": ("Hamkke · Campaign management software for agencies in Kenya",
                   "Run every campaign in one place: briefs, client approvals, budgets with VAT and WHT, M-Pesa payouts and reports. Built in Nairobi for agencies.", "Home", 1.0),
    "product.html": ("Product · Briefs, approvals, budgets, M-Pesa payouts | Hamkke",
                     "Inside Hamkke: brief to campaign, client approvals in one link, budgets with VAT and WHT, M-Pesa payouts, a media bank, results and reports.", "Product", 0.9),
    "who.html": ("Who it's for · Agencies and marketing teams | Hamkke",
                 "Hamkke is for creative, digital, PR and events agencies and in-house marketing teams in Kenya. Clients, partners and creators join free.", "Who it's for", 0.8),
    "creative-agency-software-kenya.html": ("Software for creative agencies in Kenya | Hamkke",
                                            "The campaign workspace for creative agencies in Kenya: briefs, client approvals, budgets with VAT and WHT, M-Pesa payouts and reports in one place.", "Creative agencies", 0.9),
    "influencer-campaign-management.html": ("Influencer and creator campaign management | Hamkke",
                                            "Brief creators, collect drafts, get client approval, track each post's results and pay creators on M-Pesa. Your creator roster stays private.", "Creator campaigns", 0.9),
    "client-approval-software.html": ("Client approval software for agencies | Hamkke",
                                      "Send your client one link: they watch the work, leave notes on it and approve, with every version kept. No logins, no email chains.", "Client approvals", 0.9),
    "compare.html": ("Hamkke vs ClickUp, Monday, Asana and WhatsApp | Hamkke",
                     "How Hamkke compares with ClickUp, Monday, Asana, Frame.io and WhatsApp plus Excel for running agency campaigns in Kenya.", "Compare", 0.8),
    "pricing.html": ("Pricing | Hamkke", "Pricing is coming soon. Clients, partners and creators always join free. Book a demo to set up a plan for your agency.", "Pricing", 0.7),
    "demo.html": ("Book a demo | Hamkke", "Bring a real brief: we'll set up your first campaign in Hamkke with you, live on the call.", "Book a demo", 0.8),
    "about.html": ("About Hamkke · Made in Nairobi", "Hamkke is made in Nairobi, Kenya, by Tallycheck Ltd, for the teams who make campaigns happen.", "About", 0.6),
    "privacy.html": ("Privacy Policy | Hamkke", "What Hamkke collects, why, who we share it with, and your rights under Kenya's Data Protection Act, 2019.", "Privacy Policy", 0.3),
    "terms.html": ("Terms of Service | Hamkke", "The agreement between you and Tallycheck Ltd when you use Hamkke.", "Terms of Service", 0.3),
}

ORG = {"@type": "Organization", "@id": f"{SITE}/#org", "name": "Hamkke", "legalName": "Tallycheck Ltd", "url": f"{SITE}/",
       "logo": f"{SITE}/icon-512.png", "address": {"@type": "PostalAddress", "addressLocality": "Nairobi", "addressCountry": "KE"},
       "areaServed": {"@type": "Country", "name": "Kenya"}}
APP = {"@type": "SoftwareApplication", "@id": f"{SITE}/#app", "name": "Hamkke", "url": f"{SITE}/", "image": f"{SITE}/og-image.jpg",
       "applicationCategory": "BusinessApplication", "applicationSubCategory": "Campaign management", "operatingSystem": "Web",
       "description": PAGES["index.html"][1], "publisher": {"@id": f"{SITE}/#org"}, "inLanguage": "en-KE",
       "featureList": ["Brief to campaign from a Word or PDF brief", "Client approvals in one link", "Budgets with VAT and withholding tax",
                       "Creator and partner payouts on M-Pesa", "Media bank", "Results and client reports", "Assistant"]}
SITEJ = {"@type": "WebSite", "@id": f"{SITE}/#site", "name": "Hamkke", "url": f"{SITE}/", "publisher": {"@id": f"{SITE}/#org"}, "inLanguage": "en-KE"}


def clean(page):
    return f"{SITE}/" if page == "index.html" else f"{SITE}/{page[:-5]}"


def head_tags(page, faqs):
    title, desc, crumb, _ = PAGES[page]
    url = clean(page)
    graph = [ORG, SITEJ]
    if page in ("index.html", "product.html"):
        graph.append(APP)
    if page != "index.html":
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Hamkke", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]})
    if page in faqs:
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs[page]]})
    e = html.escape
    return "\n".join([
        f"<title>{e(title)}</title>",
        f'<meta name="description" content="{e(desc)}">',
        '<meta name="robots" content="index, follow, max-image-preview:large">',
        f'<link rel="canonical" href="{url}">',
        f'<link rel="alternate" hreflang="en-KE" href="{url}"><link rel="alternate" hreflang="x-default" href="{url}">',
        '<meta name="theme-color" content="#E0102B">',
        '<link rel="icon" href="/favicon.ico" sizes="48x48">',
        '<meta property="og:type" content="website"><meta property="og:site_name" content="Hamkke"><meta property="og:locale" content="en_KE">',
        f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{SITE}/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Hamkke: Every campaign, run together.">',
        f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{SITE}/og-image.jpg">',
        '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>",
    ])


def main():
    faqs = json.load(open(os.path.join(SUN, "_faq.json")))
    refs = set()
    for page in PAGES:
        s = open(os.path.join(SUN, page)).read()
        s = re.sub(r'\n?<div class="label">.*?</div>\n?', "\n", s, flags=re.S)
        s = re.sub(r'\s*<span class="draft">Draft for legal review</span>', "", s)
        s = re.sub(r"<title>.*?</title>", "", s, count=1, flags=re.S)
        s = re.sub(r'<meta name="description"[^>]*>', "", s)
        s = s.replace('<html lang="en">', '<html lang="en-KE">')
        refs.update(re.findall(r'\.\./hero/img/[^"\')\s]+', s))
        s = s.replace("../hero/img/", "/img/")
        s = re.sub(r'href="index\.html"', 'href="/"', s)
        s = re.sub(r'href="([a-z0-9-]+)\.html(#[^"]*)?"', lambda m: f'href="/{m.group(1)}{m.group(2) or ""}"', s)
        for asset in ("site.css", "site.js", "favicon.svg", "favicon-32.png", "apple-touch-icon.png"):
            s = s.replace(f'href="{asset}"', f'href="/{asset}"').replace(f'src="{asset}"', f'src="/{asset}"')
        s = s.replace('<meta name="viewport" content="width=device-width, initial-scale=1">', '<meta name="viewport" content="width=device-width, initial-scale=1">\n' + head_tags(page, faqs), 1)
        open(os.path.join(ROOT, page), "w").write(s)
    for f in ("site.css", "site.js", "favicon.svg", "favicon.ico", "favicon-32.png", "apple-touch-icon.png", "icon-512.png", "og-image.jpg"):
        shutil.copy(os.path.join(SUN, f), ROOT)
    for r in refs:
        rel = r.replace("../hero/img/", "")
        dst = os.path.join(ROOT, "img", rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(os.path.join(SRC, "hero", "img", rel), dst)
    # 404: same as home, never indexed
    home = open(os.path.join(ROOT, "index.html")).read()
    home = home.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
    home = re.sub(r'<link rel="canonical"[^>]*>', "", home)
    open(os.path.join(ROOT, "404.html"), "w").write(home)
    # sitemap, robots, llms.txt
    urls = "".join(f"<url><loc>{clean(p)}</loc><lastmod>{UPDATED}</lastmod><priority>{PAGES[p][3]}</priority></url>" for p in PAGES)
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    open(os.path.join(ROOT, "llms.txt"), "w").write(f"""# Hamkke

> Hamkke is campaign management software for agencies in Kenya. Creative, digital, PR and events agencies and in-house marketing teams run every campaign in one place, from the client's brief to the final report and the last payment. Made in Nairobi by Tallycheck Ltd.

What Hamkke does:
- Brief to campaign: reads a client's Word or PDF brief and lays out deliverables, dates and budget lines.
- Work: one board for every campaign, a Today list for each person, nudges when work is late.
- Client approvals: clients approve work in one secure link, with no password, notes on the work itself and every version kept.
- Money: budgets the client agrees, bills and receipts per campaign, VAT (16%) and withholding tax worked out, creator and partner payouts on M-Pesa from the agency's own business account.
- Media bank: drafts, finals and brand files per campaign; clients see approved finals only.
- Creators: a private creator roster per agency, drafts, post results (connected Instagram or TikTok, or insight screenshots read automatically) and M-Pesa payouts.
- Results and reports: per-post and per-creator results, reports shared as a link, PowerPoint or PDF.
- Assistant: answers questions from the agency's own campaigns and acts only with the user's OK.
- Clients, partners and creators join free. Pricing for agencies is coming soon; book a demo.

## Pages
- [Product]({SITE}/product): everything inside Hamkke
- [Software for creative agencies in Kenya]({SITE}/creative-agency-software-kenya)
- [Creator and influencer campaign management]({SITE}/influencer-campaign-management)
- [Client approval software]({SITE}/client-approval-software)
- [Hamkke vs ClickUp, Monday, Asana and WhatsApp]({SITE}/compare)
- [Who it's for]({SITE}/who)
- [Pricing]({SITE}/pricing)
- [Book a demo]({SITE}/demo)
- [Privacy Policy]({SITE}/privacy) and [Terms of Service]({SITE}/terms)
""")
    for stale in ("og.html", "_faq.json"):
        p = os.path.join(ROOT, stale)
        if os.path.exists(p):
            os.remove(p)
    print(f"{len(PAGES)} pages, {len(refs)} media files")


if __name__ == "__main__":
    main()
