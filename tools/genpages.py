"""Builds the inner pages of the hamk.ke mockup from one shared shell (nav, sky, footer)."""
import os

OUT = os.path.expanduser("~/Hamkke-Workspace/reports/website-brainstorm/mockups/sunset")
SIGNIN = "https://staging.hamk.ke/login"   # switch to https://app.hamk.ke/login when the live server is up
UPDATED = "18 December 2026"
P = "../hero/img/product/"
Y = "../hero/img/yawnk/"

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">')


def nav(active):
    def a(href, text, key):
        return f'<a href="{href}"{" class=\"on\"" if key == active else ""}>{text}</a>'
    return (f'<nav><a class="word" href="index.html">hamkke</a>'
            f'<div class="links"><span class="bub" id="bub"></span>{a("product.html", "Product", "product")}{a("who.html", "Who it&#39;s for", "who")}{a("pricing.html", "Pricing", "pricing")}</div>'
            f'<div class="right"><a class="signin" href="{SIGNIN}">Sign in</a><a class="btn btn-white" href="demo.html">Book a demo</a><button class="mbtn" aria-label="Menu" aria-expanded="false"><i></i><i></i></button></div></nav>'
            f'<div class="msheet"><a href="product.html">Product</a><a href="who.html">Who it&#39;s for</a><a href="pricing.html">Pricing</a><a class="small" href="{SIGNIN}">Sign in</a></div>')


FOOTER = f'''<footer><div class="fglass">
  <div class="frow">
    <div class="fbrand"><p>Every campaign, run together.<br>Made in Nairobi by Tallycheck Ltd.</p></div>
    <div class="fcols">
      <div><b>Product</b><a href="product.html">Product</a><a href="who.html">Who it's for</a><a href="pricing.html">Pricing</a></div>
      <div><b>Solutions</b><a href="creative-agency-software-kenya.html">Creative agencies</a><a href="influencer-campaign-management.html">Creator campaigns</a><a href="client-approval-software.html">Client approvals</a><a href="compare.html">Compare</a></div>
      <div><b>Company</b><a href="about.html">About</a><a href="demo.html">Book a demo</a><a href="{SIGNIN}">Sign in</a></div>
      <div><b>Legal</b><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="privacy.html#delete">Delete your data</a></div>
    </div>
  </div>
  <div class="fbase"><span>© 2026 Tallycheck Ltd</span><span>hello@hamk.ke</span></div>
  <div class="giantword" aria-hidden="true">hamkke</div>
</div></footer>'''


CTA = '''<div class="glass ctabox reveal">
  <div><h3>Bring a real brief.</h3><p>We'll set up your first campaign with you, live on the call. For agencies and in-house marketing teams.</p></div>
  <div class="ctab"><a class="btn btn-white" href="demo.html">Book a demo</a></div>
</div>'''


def page(fname, title, sky, active, body, label="Mockup page · stand-in photos"):
    html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · hamkke</title><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="icon" href="favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="apple-touch-icon.png">{FONTS}<link rel="stylesheet" href="site.css"></head>
<body class="sky-{sky}">
<div class="sky"></div><div class="sun"></div><div id="stars"></div><div id="clouds"></div>
{nav(active)}
<main>
{body}
</main>
{FOOTER}
<div class="label">{label}</div>
<script src="site.js"></script>
</body></html>'''
    open(os.path.join(OUT, fname), "w").write(html)
    print("wrote", fname)


# ---------- Product ----------
product = f"""<section class="wrap phead" style="padding-bottom:5vh">
  <span class="mono tag">Product</span>
  <h1 class="display">One place to run every campaign.</h1>
  <p class="lead">Briefs, work, approvals, money, files and results. Your team, your clients and your partners, all on the same campaign.</p>
  <div style="margin-top:28px;display:flex;gap:12px;justify-content:center"><a class="btn btn-white" href="demo.html">Book a demo</a><a class="btn btn-ghost2" href="#campaigns">See what's inside ↓</a></div>
</section>
<section class="wrap herostage"><div class="browser" id="herobrowser"><div class="bbar"><i></i><i></i><i></i><span>app.hamk.ke/campaigns</span></div><div class="shotwrap"><img src="{P}board-hero.jpg" alt="The Hamkke campaign board"><span class="logopatch">hamkke</span></div></div></section>

<div class="pills" id="pills"><a href="#campaigns">Campaigns</a><a href="#work">Work</a><a href="#approvals">Approvals</a><a href="#money">Money</a><a href="#media">Media bank</a><a href="#results">Results</a><a href="#assistant">Assistant</a></div>

<section class="wrap feat" id="campaigns">
  <div class="copy reveal"><span class="mono">01 · Campaigns</span><h2 class="display">Brief in. Campaign out.</h2>
    <p>Drop in the client's brief, Word or PDF. Hamkke reads it and lays out every deliverable, date and budget line. Check it, tweak it, launch.</p>
    <div class="chips2"><span>Reads Word and PDF briefs</span><span>Deliverables, dates, budget</span><span>Ready to hand out</span></div></div>
  <div class="glass vig v-brief" data-play>
    <div class="doc"><div class="dtop"><b>BRIEF</b><span>YAWNK · Cash out your closet.pdf</span></div><i></i><i></i><i class="s"></i><i></i><i class="s"></i></div>
    <div class="arrow"><span>✦ Hamkke reads it</span></div>
    <div class="dl">
      <div class="r"><b>Hero film · 60 s</b><span>12 Jan</span><em class="av a1">WN</em></div>
      <div class="r"><b>Carousel · 4 slides</b><span>9 Jan</span><em class="av a2">BK</em></div>
      <div class="r"><b>TikTok cuts × 3</b><span>15 Jan</span><em class="av a3">+2</em></div>
      <div class="r"><b>Billboard</b><span>20 Jan</span><em class="av a4">OS</em></div>
      <div class="r tot"><b>Budget</b><span>KES 2,262,000</span></div>
    </div>
  </div>
</section>

<section class="wrap feat flip" id="work">
  <div class="copy reveal"><span class="mono">02 · Work</span><h2 class="display">Every piece moves. Nobody chases.</h2>
    <p>Hand out the work and everyone sees what's theirs today. Every campaign moves left to right, and when something's late, the right person gets a nudge in one tap.</p>
    <div class="chips2"><span>A Today list for everyone</span><span>One board for every campaign</span><span>Nudges, not chasing</span></div></div>
  <div class="glass vig v-board" data-play>
    <div class="cols"><div><b>Brief</b></div><div><b>Make</b></div><div><b>Approve</b></div><div><b>Live</b></div></div>
    <div class="ghosts"><i style="left:0;top:58px"></i><i style="left:calc((100% - 22px) / 4);top:58px"></i><i style="left:calc((100% - 22px) / 4);top:128px"></i><i style="left:calc((100% - 22px) / 2);top:128px"></i><i style="left:calc((100% - 22px) * .75);top:58px"></i><i style="left:calc((100% - 22px) * .75);top:128px"></i></div>
    <div class="mover"><span class="mono">YAWNK</span><b>Carousel · 4 slides</b><small>Brian · due 9 Jan</small></div>
    <div class="nudge">🔔 Nudge sent to Wanjiru</div>
  </div>
</section>

<section class="wrap feat" id="approvals">
  <div class="copy reveal"><span class="mono">03 · Approvals</span><h2 class="display">Clients say yes in one link.</h2>
    <p>Your client opens a link, watches the work, leaves notes on it and approves. No passwords, no email chains, no "which version?". Your own approver can sign off first.</p>
    <div class="chips2"><span>One link, no login</span><span>Notes on the work itself</span><span>Every version kept</span></div></div>
  <div class="glass vig v-approve" data-play>
    <div class="phone sm"><video src="../hero/img/reel.mp4" poster="../hero/img/reel-poster.jpg" autoplay muted loop playsinline></video>
      <div class="sheet"><span class="mono" style="opacity:.7;font-size:10px">For your OK</span><b>Reel · stairs</b><small>from Wanjiru · 0:06</small><div class="sbtn"><button class="ghost">Changes</button><button class="apv">Approve</button></div></div></div>
    <div class="toast t1">✓ Grace approved Reel · stairs</div><div class="toast t2">Everyone on the campaign was told</div>
  </div>
</section>

<section class="wrap feat flip" id="money">
  <div class="copy reveal"><span class="mono">04 · Money</span><h2 class="display">The money side, done properly.</h2>
    <p>Quote the client and get the budget agreed in one link. Track every bill and receipt against the campaign, and pay partners on M-Pesa from your own business account. VAT and withholding tax worked out for you.</p>
    <div class="chips2"><span>Budgets the client agrees</span><span>VAT 16% and WHT built in</span><span>Payouts on M-Pesa</span></div></div>
  <div class="glass vig v-money" data-play>
    <div class="led"><div class="lh"><b>Budget · v2</b><span class="okp">Agreed by Grace</span></div>
      <div class="ln"><span>Hero film</span><span>640,000</span></div><div class="ln"><span>Billboard, 4 weeks</span><span>310,000</span></div><div class="ln"><span>Creators × 6</span><span>480,000</span></div><div class="ln"><span>Paid social</span><span>520,000</span></div>
      <div class="ln sub"><span>VAT 16% <em>✓</em></span><span>312,000</span></div>
      <div class="ln tot"><span>Total</span><span>KES <b class="count" data-to="2262000">0</b></span></div></div>
    <div class="sms2"><b>M-Pesa</b> KES 85,000.00 sent to OTIENO SIGNS · receipt filed</div>
  </div>
</section>

<section class="wrap feat" id="media">
  <div class="copy reveal"><span class="mono">05 · Media bank</span><h2 class="display">Every file. One media bank.</h2>
    <p>Drafts, finals and brand files for every campaign, in one place. Your client sees the approved finals only, and money files stay with the people who see money.</p>
    <div class="chips2"><span>Finals, drafts, brand assets</span><span>Clients see finals only</span><span>Nothing lost in a chat</span></div></div>
  <div class="glass vig v-media" data-play>
    <div class="seg2"><span class="on">Everything</span><span>What your client sees</span></div>
    <div class="mg">
      <div data-k="draft" style="background-image:url({Y}f10.jpg)"><i>Draft</i></div><div data-k="final" style="background-image:url({Y}f18.jpg)"><i>Final</i></div><div data-k="draft" style="background-image:url({Y}f3.jpg)"><i>Rough cut</i></div>
      <div data-k="final" style="background-image:url({Y}f26.jpg)"><i>Final</i></div><div data-k="asset" class="logo"><b>YAWNK</b><i>Brand</i></div><div data-k="final" style="background-image:url({Y}g30.jpg)"><i>Final</i></div>
      <div data-k="draft" style="background-image:url({Y}f58.jpg)"><i>Grade test</i></div><div data-k="final" style="background-image:url({Y}f34.jpg)"><i>Final</i></div><div data-k="draft" style="background-image:url({Y}g54.jpg)"><i>v1</i></div>
    </div>
  </div>
</section>

<section class="wrap feat flip" id="results">
  <div class="copy reveal"><span class="mono">06 · Results</span><h2 class="display">Numbers in. Report out.</h2>
    <p>Results come in as posts go live. Hamkke reads insight screenshots for you, you confirm the numbers, and the report builds itself, ready to share as a link, PowerPoint or PDF.</p>
    <div class="chips2"><span>Per post, per creator</span><span>Screenshots read for you</span><span>Reports in one click</span></div></div>
  <div class="glass vig v-results" data-play>
    <div class="kpis"><div><span>Views</span><b class="count" data-to="775300" data-fmt="k">0</b></div><div><span>Engagement</span><b class="count" data-to="8" data-fmt="pct">0</b></div><div><span>Posts live</span><b>5/5</b></div></div>
    <div class="bars"><i style="--h:62%"></i><i style="--h:88%"></i><i style="--h:45%"></i><i style="--h:100%"></i><i style="--h:70%"></i><i style="--h:54%"></i><i style="--h:80%"></i></div>
    <div class="rep">📄 Report ready · <b>Share with YAWNK</b></div>
  </div>
</section>

<section class="wrap feat" id="assistant">
  <div class="copy reveal"><span class="mono">07 · The assistant</span><h2 class="display">Just ask Hamkke.</h2>
    <p>Ask what's late, who hasn't posted or what needs you today. Hamkke answers from your own campaigns, and it never changes anything without your OK.</p>
    <div class="chips2"><span>Answers from your campaigns</span><span>Writes the client update</span><span>Acts only on your OK</span></div></div>
  <div class="glass vig v-chat" data-play>
    <div class="msg me">What's late on Cash out your closet?</div>
    <div class="msg bot typing"><i></i><i></i><i></i></div>
    <div class="msg bot ans">Two things. Wanjiru's TikTok cut is due today, and the billboard proof is still with Otieno Signs. Want me to nudge them both?</div>
    <div class="confirm"><span>Nudge Wanjiru and Otieno Signs?</span><button>Yes, nudge</button></div>
  </div>
</section>

<section class="wrap kenya reveal">
  <h2 class="display">Built for how Kenya works.</h2>
  <div class="ktags"><span>KES</span><span>VAT 16%</span><span>Withholding tax</span><span>M-Pesa payouts</span><span>Sign in with email</span><span>Client links, no passwords</span><span>Your data stays yours</span></div>
</section>
{CTA}"""
page("product.html", "Product", "golden", "product", product, "Mockup page · real board screen from the demo agency; the animated parts are built in code")

# ---------- Who it's for ----------
who = f'''<section class="wrap phead">
  <span class="mono tag">Who it's for</span>
  <h1 class="display">Built for the teams that run campaigns.</h1>
  <p class="lead">Agencies and in-house marketing teams. Everyone else on the campaign joins free.</p>
</section>
<section class="wrap cards">
  <div class="glass card reveal"><span class="mono">Agencies</span><h3>Run every client's campaigns in one place.</h3><p>Creative, digital, PR and events agencies, from 5 people to 80.</p>
    <ul><li>Briefs become campaigns in minutes</li><li>Clients approve without email chains</li><li>Budgets, bills and payouts that add up</li><li>A report the client actually reads</li></ul></div>
  <div class="glass card reveal"><span class="mono">Marketing teams</span><h3>See every campaign, every agency, every shilling.</h3><p>Brands and in-house teams who work with agencies, creators and partners.</p>
    <ul><li>Every campaign and its progress in one view</li><li>Approve work and budgets in one link</li><li>All your files in one media bank</li><li>Results and reports when it's done</li></ul></div>
</section>
<section class="wrap" style="margin-top:12vh">
  <h2 class="display reveal" style="text-align:center">Everyone else joins free.</h2>
  <div class="cards cards3" style="margin-top:36px">
    <div class="glass card reveal"><span class="mono">Clients</span><h3>See it all.</h3><p>Approvals, budgets, progress and reports, in one link.</p></div>
    <div class="glass card reveal"><span class="mono">Partners</span><h3>Know what's needed.</h3><p>Printers, billboard owners, studios: clear jobs, bills sent, payments recorded.</p></div>
    <div class="glass card reveal"><span class="mono">Creators</span><h3>Get it done, get paid.</h3><p>Clear tasks and deadlines, work handed in one place, paid to M-Pesa.</p></div>
  </div>
</section>
{CTA}'''
page("who.html", "Who it's for", "golden", "who", who)

# ---------- Pricing ----------
pricing = f'''<section class="wrap phead" style="padding-bottom:4vh">
  <span class="mono tag">Pricing</span>
  <h1 class="display">Pricing is coming soon.</h1>
  <p class="lead">We're setting up our first agencies one by one. Book a demo and we'll find a plan that fits your team.</p>
  <div style="margin-top:30px"><a class="btn btn-white" href="demo.html">Book a demo</a></div>
</section>
<section class="wrap cards cards3" style="margin-top:6vh">
  <div class="glass card reveal"><span class="mono">Always free</span><h3>Clients, partners and creators.</h3><p>Only the team running the campaign pays. Everyone you invite joins free.</p></div>
  <div class="glass card reveal"><span class="mono">Made for Kenya</span><h3>KES, VAT and M-Pesa.</h3><p>Billed in shillings, with VAT and withholding tax built in.</p></div>
  <div class="glass card reveal"><span class="mono">Set up with you</span><h3>Your first campaign, together.</h3><p>We set up your first campaign with you, on the call.</p></div>
</section>'''
page("pricing.html", "Pricing", "dusk", "pricing", pricing)

# ---------- Book a demo ----------
demo = '''<section class="wrap phead" style="padding-bottom:5vh">
  <span class="mono tag">Book a demo</span>
  <h1 class="display">Bring a real brief.</h1>
  <p class="lead">Tell us a little about your team. We'll set up your first campaign with you, live on the call.</p>
</section>
<section class="wrap formwrap">
  <div>
    <form class="glass reveal" id="demoform">
      <label>Your name<input required name="name" autocomplete="name"></label>
      <label>Company<input required name="company" autocomplete="organization"></label>
      <label>Work email<input required type="email" name="email" autocomplete="email"></label>
      <label>Phone<input type="tel" name="phone" autocomplete="tel"></label>
      <label>You are<select name="type"><option>An agency</option><option>An in-house marketing team</option><option>Something else</option></select></label>
      <label>Team size<select name="size"><option>1–5</option><option>6–20</option><option>21–80</option><option>80+</option></select></label>
      <label class="full">What are you working on? (optional)<textarea name="note" placeholder="A campaign coming up, how you work today, what's painful…"></textarea></label>
      <div class="full" style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap">
        <small style="opacity:.75">We only use this to reply to you. <a href="privacy.html" style="color:var(--yellow)">Privacy</a></small>
        <button class="btn btn-white" type="submit">Book a demo</button></div>
    </form>
    <div class="glass thanks" id="thanks"><h3>Thank you.</h3><p style="margin-top:10px;opacity:.9">We'll get back to you within one working day to find a time.</p></div>
  </div>
  <div class="glass steps3 reveal"><span class="mono" style="color:var(--yellow)">What happens next</span>
    <ol style="margin-top:14px"><li>We reply within one working day to find a time.</li><li>A 30-minute call. Bring a real brief if you have one.</li><li>We set up your first campaign with you, then you invite your team and client.</li></ol></div>
</section>'''
page("demo.html", "Book a demo", "golden", "", demo, "Mockup page · the form doesn't send anything yet")

# ---------- About ----------
about = f"""<section class="wrap phead" style="text-align:left;padding-bottom:4vh">
  <span class="mono tag">About</span>
  <h1 class="display" style="margin-left:0;max-width:16ch">Made in Nairobi, for the teams who make campaigns happen.</h1>
  <p class="lead" style="margin-left:0">Hamkke is made by Tallycheck Ltd, a software company in Nairobi, Kenya.</p>
</section>

<section class="wrap statement reveal">
  <p>Campaigns rarely fail on ideas.</p>
  <p class="y">They fail in the chase.</p>
  <p class="s">Approvals lost in a chat. A budget in someone's spreadsheet. A final file nobody can find. A creator asking, again, when they'll be paid. Good people, chasing all day. We built Hamkke so the chasing stops and the work gets the attention.</p>
</section>

<section class="wrap row">
  <div class="copy reveal"><span class="mono">How we build</span><h2 class="display">With a real agency, one real campaign at a time.</h2>
    <p>We build Hamkke alongside a creative agency in Nairobi. Every feature starts as something their team hit on a real campaign: a brief that took a day to set up, a client who couldn't find the latest version, a payout nobody could trace. If it doesn't make their day easier, it doesn't ship.</p></div>
  <div class="glass shot photo reveal"><img loading="lazy" src="../hero/img/stock/brief.jpg" alt="A team planning a campaign with sketches and sticky notes"></div>
</section>

<section class="wrap" style="margin-top:8vh">
  <h2 class="display reveal" style="text-align:center">What we believe.</h2>
  <div class="cards beliefs" style="margin-top:36px">
    <div class="glass card reveal"><span class="mono">01</span><h3>Nothing left hanging.</h3><p>Every piece of work has an owner, a next step and a date. Nobody should have to chase.</p></div>
    <div class="glass card reveal"><span class="mono">02</span><h3>Plain words.</h3><p>No jargon, no clutter. If it needs a training day to understand, we've built it wrong.</p></div>
    <div class="glass card reveal"><span class="mono">03</span><h3>Made for Kenya.</h3><p>Shillings, VAT and withholding tax, M-Pesa. Built for how teams here actually work, not adapted from somewhere else.</p></div>
    <div class="glass card reveal"><span class="mono">04</span><h3>Your work stays yours.</h3><p>Your clients, your creators, your numbers. Never shown to another agency, never sold.</p></div>
  </div>
</section>


<div class="glass ctabox reveal">
  <div><h3>Run your next campaign with us.</h3><p>Book a demo and bring a real brief. Want to build Hamkke with us instead? Write to <a href="mailto:hello@hamk.ke" style="color:var(--yellow)">hello@hamk.ke</a>.</p></div>
  <div class="ctab"><a class="btn btn-white" href="demo.html">Book a demo</a></div>
</div>"""
page("about.html", "About", "dusk", "", about, "Mockup page")

# ---------- Legal pages (structure follows yawnk.com/privacy and /terms) ----------
def legal(fname, eyebrow, title, lead, inshort, sections, still):
    toc = "".join(f'<li><a href="#{sid}">{h}</a></li>' for sid, h, _ in sections)
    secs = "".join(f'<section id="{sid}"><h2>{h}</h2>{b}</section>' for sid, h, b in sections)
    short = "".join(f"<li>{x}</li>" for x in inshort)
    body = f"""<header class="wrap lhead">
  <span class="mono tag">{eyebrow}</span>
  <h1 class="display">{title}</h1>
  <p class="lead">{lead}</p>
  <p class="upd">Last updated {UPDATED} <span class="draft">Draft for legal review</span></p>
</header>
<div class="wrap lgrid">
  <div class="ltoc" role="navigation" aria-label="On this page"><div class="mono">On this page</div><ul>{toc}</ul></div>
  <article class="glass prose">
    <aside class="inshort"><div class="mono">In short</div><ul>{short}</ul></aside>
    {secs}
    <div class="still"><h3>Still stuck?</h3><p>{still} A real person reads every message.</p></div>
  </article>
</div>"""
    page(fname, title, "night", "", body, "Mockup page · DRAFT legal text, to be checked by a lawyer before launch")


def table(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


legal("privacy.html", "Your data", "Privacy Policy",
 "What we collect, why, who we share it with, and your rights under Kenya's Data Protection Act, 2019.",
 ["We collect what we need to run your campaigns: accounts, briefs, files, approvals, money records and results.",
  "We share only what's needed to run Hamkke: with our hosting, email and payment providers, and with the people on your campaign.",
  "We never sell your data, and one agency never sees another agency's people, work or numbers.",
  "You can see, correct or delete your data any time: email <a href=\"mailto:privacy@hamk.ke\">privacy@hamk.ke</a>."],
 [
 ("who", "Who we are", "<p>Hamkke is run by <b>Tallycheck Ltd</b>, a company registered in Kenya and based in Nairobi. Contact: <a href=\"mailto:privacy@hamk.ke\">privacy@hamk.ke</a>.</p><p>When an agency or marketing team puts its campaigns into Hamkke (its team, clients, partners, creators and files), the agency decides what goes in and we handle that data for them, on their instructions. For our own website, demo requests and customer accounts, we are the data controller.</p>"),
 ("collect", "What we collect", table(["Data", "Examples"], [
    ["Account", "Name, work email, role, company; sign-in codes are sent to your email"],
    ["Campaigns", "Briefs, deliverables, dates, tasks, comments, approvals and versions"],
    ["Files", "Drafts, finals, brand assets and receipts in the media bank"],
    ["Money", "Budgets, quotes, invoices, partner bills, receipts, VAT and withholding tax, payout records and the M-Pesa numbers payouts go to"],
    ["Connected accounts", "Only if a creator connects Instagram or TikTok: profile, follower count and statistics of recent posts (read-only)"],
    ["Demo requests", "What you type in the form: name, company, email, phone, team size, note"],
    ["Technical", "Sign-in times, device and browser, IP address, to keep Hamkke secure"]])),
 ("why", "Why we use it", "<ul><li><b>To run Hamkke for you</b> <i>(our contract with you)</i>: show the right work to the right people, send sign-in codes and notifications, keep budgets and payout records.</li><li><b>To power the assistant</b> <i>(our contract with you)</i>: reading briefs and insight screenshots and answering questions. This runs on Microsoft Azure's AI service, which does not use your data to train its models.</li><li><b>To keep Hamkke safe</b> <i>(our legitimate interest)</i>: preventing misuse, fraud and break-ins.</li><li><b>To meet the law</b> <i>(legal obligation)</i>: tax and accounting records, and requests from Kenyan authorities.</li><li><b>To reply to you</b> <i>(your request)</i>: when you book a demo or write to us.</li></ul>"),
 ("share", "Who we share it with", "<p>We don't sell your data. We share only what each one needs:</p><ul><li><b>People on your campaign:</b> your team, clients, partners and creators see what their role allows. Clients see what the agency shares, such as approved finals and reports.</li><li><b>Microsoft Azure:</b> hosts our website, database, files and AI.</li><li><b>Resend:</b> sends our emails, such as sign-in codes and notifications.</li><li><b>Safaricom M-Pesa:</b> payout details, only when an agency turns on payouts from its own business account.</li><li><b>Meta and TikTok:</b> only when a creator chooses to connect an account.</li><li><b>Authorities:</b> when Kenyan law requires it.</li></ul>"),
 ("where", "Where your data is stored", "<p>Our servers are in Microsoft Azure data centres, which may be outside Kenya. Some providers, such as our email service, may process data in other countries. Where data leaves Kenya, we use the safeguards the Data Protection Act, 2019 requires.</p>"),
 ("keep", "How long we keep it", "<ul><li><b>Workspace and account data:</b> while the workspace or account is open.</li><li><b>Invoices, payment and payout records:</b> 5 years, as Kenyan tax law requires.</li><li><b>Connected Instagram or TikTok data:</b> deleted straight away when the account is disconnected.</li><li><b>Demo requests:</b> up to 12 months if we don't end up working together.</li></ul><p>When an account or workspace is closed, we delete or anonymise its data within 30 days, except what we must keep by law.</p>"),
 ("rights", "Your rights", "<p>Under the Data Protection Act, 2019 you can:</p><ul><li>be told what data we hold about you, and get a copy;</li><li>correct anything that's wrong;</li><li>have your data deleted;</li><li>object to how it's used, or withdraw consent;</li><li>complain to the Office of the Data Protection Commissioner (<a href=\"https://www.odpc.go.ke\">odpc.go.ke</a>).</li></ul><p>Email <a href=\"mailto:privacy@hamk.ke\">privacy@hamk.ke</a> and we'll reply within 7 days. If the data was added by an agency, we may pass your request to that agency.</p>"),
 ("delete", "Deleting your data", "<ul><li><b>Your account:</b> in the app, Profile → Settings → Delete account, or email us.</li><li><b>Instagram or TikTok:</b> Profile → Connected accounts → Disconnect, or remove Hamkke in the platform's own settings.</li></ul>"),
 ("security", "Security", "<p>All traffic to Hamkke is encrypted (HTTPS). Sensitive details, such as social access tokens and tax numbers, are also encrypted where they're stored. Access is limited by role and by company, and important actions are logged. No system is perfect; if something goes wrong that affects you, we'll tell you and the Data Protection Commissioner as the law requires.</p>"),
 ("cookies", "Cookies", "<p>We use cookies only to keep you signed in and keep Hamkke secure. We don't use advertising cookies. If we add anything else, we'll update this page first.</p>"),
 ("age", "Age", "<p>Hamkke is for people aged 18 and over. We don't knowingly collect data from children; if we find we have, we delete it.</p>"),
 ("changes", "Changes to this policy", "<p>If we make important changes, we'll email workspace owners or show a notice in Hamkke before they apply.</p>"),
 ], "Email us at <a href=\"mailto:privacy@hamk.ke\">privacy@hamk.ke</a>.")

legal("terms.html", "The rules", "Terms of Service",
 "The agreement between you and Tallycheck Ltd when you use Hamkke.",
 ["You must be 18 or over, and the details you give us must be true.",
  "Your work stays yours. We only use it to run Hamkke for you.",
  "The team running the campaign pays for Hamkke. Clients, partners and creators join free.",
  "Payouts go from your own M-Pesa business account. Hamkke works out VAT and withholding tax, but you check and file your own taxes."],
 [
 ("about", "About these terms", "<p>These terms are an agreement between you and <b>Tallycheck Ltd</b>, a company registered in Kenya, which makes Hamkke. By using Hamkke you agree to them and to our <a href=\"privacy.html\">Privacy Policy</a>. If you use Hamkke for an organisation, you confirm you can agree for it. Kenyan law applies.</p>"),
 ("account", "Your account", "<ul><li>You must be at least <b>18 years old</b>.</li><li>Give true details and keep your sign-in safe. You're responsible for what happens on your account.</li><li>Tell us straight away at <a href=\"mailto:hello@hamk.ke\">hello@hamk.ke</a> if you think someone else is using it.</li></ul>"),
 ("how", "How Hamkke works", "<p>An agency or marketing team (the <b>workspace</b>) runs its campaigns in Hamkke and invites the people it works with. The workspace owner decides who joins and what each person can see, and is responsible for the people they invite.</p><p>The agreements for the work itself, between an agency and its clients, partners and creators, are between them. Hamkke is where the campaign runs, not a party to those agreements.</p>"),
 ("fees", "Fees", table(["Who", "Pays"], [["The workspace (agency or marketing team)", "The plan fee in your order or agreement with us. Pricing is coming soon."], ["Clients", "Nothing"], ["Partners and creators", "Nothing"]]) + "<p>We'll tell you before fees change.</p>"),
 ("money", "Payments and payouts", "<ul><li>Hamkke works out budgets, quotes, VAT and withholding tax to help you. You're responsible for checking the figures and for your own tax filings.</li><li>Payouts to creators and partners are sent from <b>your organisation's own M-Pesa business account</b>, under your agreement with Safaricom.</li><li>Payments between agencies and their clients are made between them, as they agree.</li></ul>"),
 ("not", "What you may not do", "<ul><li>Upload anything unlawful, or anything you don't have the rights to.</li><li>Share people's details without the right to.</li><li>Try to break into, overload, copy or resell Hamkke.</li><li>Use Hamkke to send spam or to mislead anyone.</li></ul>"),
 ("content", "Your content", "<p>What you put into Hamkke stays yours. You give us permission to store and process it only to run Hamkke for you. You confirm you have the right to upload it, including your clients', partners' and creators' details.</p>"),
 ("assistant", "The assistant", "<p>The assistant and the reading of briefs and screenshots can make mistakes. Check important details before you rely on them. The assistant never changes anything without your OK.</p>"),
 ("social", "Instagram and TikTok", "<p>Connecting Instagram or TikTok is optional and read-only, and stays subject to their own terms. Hamkke is not made or endorsed by Meta or TikTok.</p>"),
 ("liability", "Liability", "<p>We work hard to keep Hamkke running and your data safe. As far as the law allows, we're not responsible for indirect losses such as lost profits or lost business, and our total responsibility to you is limited to the fees you paid us in the 12 months before the claim. Nothing here limits responsibility that the law doesn't allow us to limit.</p>"),
 ("closing", "Suspension and closing accounts", "<ul><li>You can stop using Hamkke at any time and ask for a copy of your data.</li><li>We may suspend or close an account that breaks these terms, after giving notice where we reasonably can.</li></ul>"),
 ("changes", "Changes", "<p>We may update these terms. If a change matters, we'll email workspace owners or show a notice in Hamkke before it applies. The date at the top shows the latest version.</p>"),
 ], "Email us at <a href=\"mailto:hello@hamk.ke\">hello@hamk.ke</a>.")


# ---------- Search landing pages (one topic each, real content, FAQ) ----------
def faq_html(qs):
    return '<section class="wrap faq" style="margin-top:12vh"><h2 class="display reveal" style="text-align:center">Questions people ask.</h2><div class="faqs">' + "".join(
        f'<details class="glass reveal"><summary>{q}</summary><p>{a}</p></details>' for q, a in qs) + '</div></section>'

FAQ_CORE = [
 ("Does Hamkke work with M-Pesa?", "Yes. You can pay creators and partners on M-Pesa straight from Hamkke, from your own M-Pesa business account, and the receipt is saved to the campaign."),
 ("Does Hamkke handle VAT and withholding tax?", "Yes. Budgets, quotes and bills work out VAT at 16% and withholding tax for you, in Kenya shillings. You still file with KRA as usual."),
 ("Do my clients need an account or a password?", "No. Clients approve work, see budgets and read reports through a secure link. They join free."),
 ("Can other agencies see our clients, creators or numbers?", "Never. Every agency's workspace is kept separate, and your people, work and numbers are only visible to the people you invite."),
 ("Can Hamkke read our client's brief?", "Yes. Drop in a Word or PDF brief and Hamkke lays out the deliverables, dates and budget lines for you to check."),
 ("How much does Hamkke cost?", "Pricing is coming soon. Book a demo and we'll set up a plan that fits your team. Clients, partners and creators always join free."),
]

def landing(fname, title, sky, eyebrow, h1, lead, blocks, qs, label):
    body = f"""<section class="wrap phead">
  <span class="mono tag">{eyebrow}</span>
  <h1 class="display">{h1}</h1>
  <p class="lead">{lead}</p>
  <div style="margin-top:28px;display:flex;gap:12px;justify-content:center"><a class="btn btn-white" href="demo.html">Book a demo</a><a class="btn btn-ghost2" href="product.html">See the product</a></div>
</section>
{blocks}
{faq_html(qs)}
{CTA}"""
    page(fname, title, sky, "", body, label)
    return qs

def cards(items, cols=3):
    return f'<section class="wrap cards{" cards3" if cols==3 else ""}" style="margin-top:4vh">' + "".join(
        f'<div class="glass card reveal"><span class="mono">{t}</span><h3>{h}</h3><p>{p}</p></div>' for t, h, p in items) + '</section>'

def steps(title, items):
    return f'<section class="wrap" style="margin-top:12vh"><h2 class="display reveal" style="text-align:center">{title}</h2><div class="cards cards3" style="margin-top:36px">' + "".join(
        f'<div class="glass card reveal"><span class="mono">{i+1:02d}</span><h3>{h}</h3><p>{p}</p></div>' for i, (h, p) in enumerate(items)) + '</div></section>'

LANDING_FAQ = {}

LANDING_FAQ["creative-agency-software-kenya.html"] = landing("creative-agency-software-kenya.html", "Software for creative agencies in Kenya", "golden", "For creative agencies",
 "Software for creative agencies in Kenya.",
 "Hamkke is the campaign workspace for creative, digital, PR and events agencies in Nairobi and across Kenya: briefs, client approvals, budgets with VAT and withholding tax, M-Pesa payouts, files and reports, in one place.",
 cards([("The brief", "Brief to campaign in minutes.", "Drop in the client's Word or PDF brief. Hamkke lays out every deliverable, date and budget line, ready to hand out."),
        ("The client", "Approvals in one link.", "Your client watches the work, leaves notes on it and says yes. No passwords, no email chains, no 'which version?'."),
        ("The money", "Budgets that add up.", "Quotes the client agrees, bills and receipts per campaign, VAT and withholding tax worked out, partners paid on M-Pesa.")])
 + steps("How agencies use Hamkke.", [("Brief in", "The client's brief becomes a campaign with deliverables, dates and a budget."), ("Work out", "Your team, creators and partners each see what's theirs today, and late work gets a nudge."), ("Results back", "Posts go live, numbers come in, and the client report builds itself.")]),
 FAQ_CORE, "")

LANDING_FAQ["influencer-campaign-management.html"] = landing("influencer-campaign-management.html", "Creator and influencer campaign management", "dusk", "Creator campaigns",
 "Run creator and influencer campaigns without the chase.",
 "Brief your creators, collect their drafts, get the client's approval, track every post's results and pay creators on M-Pesa. Your creator list stays private to your agency.",
 cards([("Your creators", "A private roster.", "Keep your creators, their platforms and their rates in one place. Other agencies never see them."),
        ("Their work", "Drafts, approvals, posts.", "Creators hand in drafts in one place, your team and the client approve them, and posts go live on time."),
        ("Their pay", "Paid on M-Pesa.", "Pay creators straight to M-Pesa from your own business account, with the receipt saved to the campaign.")])
 + steps("From brief to paid creator.", [("Invite", "Creators join your roster with your link, sign in with their email and see their tasks."), ("Approve", "Drafts and captions go to your approver and the client before anything posts."), ("Report and pay", "Hamkke reads insight screenshots, you confirm the numbers, the report builds itself and creators get paid.")]),
 [("Can creators use Hamkke on their phone?", "Yes. Creators sign in with their email, see their tasks, hand in drafts and see their payments from any phone."),
  ("How do you get each post's numbers?", "Creators can connect Instagram or TikTok (read-only), or send a screenshot of their insights. Hamkke reads the screenshot for you, and you confirm the numbers."),
  ("Is our creator list private?", "Yes. Your roster, rates and notes are only visible to your agency, never to other agencies on Hamkke.")] + FAQ_CORE[:3], "")

LANDING_FAQ["client-approval-software.html"] = landing("client-approval-software.html", "Client approval software for agencies", "golden", "Client approvals",
 "Client approvals in one link.",
 "Send your client one link. They watch the work, leave notes on it and approve, with every version kept. No logins, no email chains, no lost feedback.",
 cards([("For the client", "No password needed.", "Clients open a secure link on any phone or laptop and see exactly what's waiting for them."),
        ("For your team", "Notes on the work itself.", "Feedback lands on the draft, not in a chat. Every version is kept, so nobody asks 'which one?'."),
        ("For the record", "Everyone is told.", "When the client approves, the right people hear about it at once, and the approval is saved with the work.")])
 + steps("How approvals work in Hamkke.", [("Send", "Your team marks a draft ready and the client gets a link."), ("Review", "The client watches, comments on the work and approves or asks for changes."), ("Done", "The approval is recorded, everyone is told, and the final goes to the media bank.")]),
 [("Can our own approver sign off first?", "Yes. You can set a final approver on your side, so work reaches the client only after your OK."),
  ("What can clients see?", "Only what you share: work waiting for their OK, approved finals, budgets you've sent and reports.")] + FAQ_CORE[2:4], "")

COMPARE_ROWS = [
 ("Client's brief turned into a campaign", "✓ Built in", "Manual set-up", "Manual set-up"),
 ("Client approvals in one link, no login", "✓ Built in", "Guest access, often paid seats", "Forwarded files and messages"),
 ("Budgets in KES with VAT and withholding tax", "✓ Built in", "Not built in", "Your own spreadsheet"),
 ("Creator and partner payouts on M-Pesa", "✓ Built in", "Not built in", "Paid outside, receipts lost"),
 ("Creator roster, drafts and post results", "✓ Built in", "Custom set-up", "Chats and screenshots"),
 ("One media bank, clients see finals only", "✓ Built in", "Separate file tool", "Drive links in chats"),
 ("Client reports that build themselves", "✓ Built in", "Manual", "Manual"),
]
cmp_table = ('<section class="wrap" style="margin-top:4vh"><div class="glass prose" style="width:auto;padding:30px"><div class="tbl"><table><thead><tr><th></th><th>Hamkke</th><th>ClickUp, Monday, Asana</th><th>WhatsApp, Excel and Drive</th></tr></thead><tbody>'
             + "".join(f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in COMPARE_ROWS)
             + '</tbody></table></div><p style="margin-top:14px;font-size:14px;opacity:.75">ClickUp, Monday and Asana are great general project tools, and Frame.io is great for video review. Hamkke is built for one job: running agency campaigns in Kenya, with the client, the creators and the money in the same place.</p></div></section>')
LANDING_FAQ["compare.html"] = landing("compare.html", "Hamkke vs ClickUp, Monday, Asana and WhatsApp", "dusk", "Compare",
 "Hamkke vs ClickUp, Monday, Asana and WhatsApp.",
 "General project tools weren't built for agencies in Kenya. Here's what's different when the campaign, the client and the money live in one place.",
 cmp_table + cards([("Switching", "Keep what works.", "Bring your clients, creators and live campaigns over one at a time. We set up your first campaign with you."),
        ("Your team", "Nothing to learn.", "Plain words and one board for every campaign. If it needs a training day, we've built it wrong."),
        ("Your clients", "They'll notice.", "Clients get a clean link to approve work and see budgets, instead of a chat thread.")]),
 [("Is Hamkke a replacement for ClickUp or Monday?", "For running agency campaigns, yes: briefs, work, client approvals, budgets, payouts, files and reports are all in Hamkke. Some teams keep a general tool for internal projects."),
  ("Is Hamkke a replacement for Frame.io?", "For client approvals on campaign work, yes. Hamkke keeps drafts, notes, versions and approvals with the campaign, alongside the budget and the report.")] + FAQ_CORE[:3], "")

import json
open(os.path.join(OUT, "_faq.json"), "w").write(json.dumps({**LANDING_FAQ, "pricing.html": FAQ_CORE}))
