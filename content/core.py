"""Core pages: home, websites, SEO, work, about, contact, privacy, guides index, 404.

These pages are read by businesses anywhere, so they carry no prices. Rand prices live on the
South African city landing pages (content/landing/*.py, market "za")."""
from content import offer as O


def pages(b, posts: list[dict]) -> list[dict]:
    md, esc, inline = b.md, b.esc, b.inline
    out = []

    def chips(items):
        return '<ul class="chips">' + "".join(f'<li><a href="/{s}">{esc(n)}</a></li>' for s, n in items) + "</ul>"

    def facts(items):
        return '<ul class="facts">' + "".join(f"<li>{inline(f)}</li>" for f in items) + "</ul>"

    web_cities = [(s, n) for s, n in O.FOOTER_WEB if "wordpress" not in s]
    za_web = ", ".join(f"[{n.split()[-1]}](/{s})" for s, n in web_cities)
    za_seo = ", ".join(f"[{n.replace('SEO ', '')}](/{s})" for s, n in O.FOOTER_SEO)

    # ------------------------------------------------------------------ home
    home_faqs = [
        ("How much does a website cost?",
         "It depends on how many pages you need. I’ll give you a fixed price before any work starts, so you know exactly what you’re paying. If you’re in South Africa, you’ll find rand pricing on the city pages: " + za_web + "."),
        ("How long does it take?",
         "Most sites are ready in 1–3 days once I know what you do, where you work and how customers should get hold of you. Photos and a logo help, but you can send those later."),
        ("Will my site show up on Google?",
         "I build every site so Google can understand it, with a page for each service and the areas you work in. I can’t promise a ranking, and nobody honest can. If you want to show up for more searches over time, that’s what [SEO](/seo) is for."),
        ("Is hosting included?",
         "Yes. Hosting is free for as long as your site is with me. I set it up as part of the build, so your site goes live the day it’s finished."),
        ("Do you work with businesses outside South Africa?",
         "Yes. I’m based in Cape Town and work with clients in South Africa and the US. Everything happens over WhatsApp, email or video calls, so being in a different city or country isn’t a problem."),
    ]
    home = f'''<section class="hero"><div class="wrap hero-grid"><div>
<p class="eyebrow">Website design and SEO · Cape Town</p>
<h1>Websites and SEO for small businesses that want more calls</h1>
<p class="lede">Someone near you is searching for what you do right now. I build the website they land on, write the words for it, and set it up so calling or messaging you takes one tap. Most sites are live within 1–3 days.</p>
{facts(O.INTL_WEB_FACTS)}
{b.cta_buttons()}
{b.person_chip()}
</div>{b.search_sketch("roofer st louis", "Roofing contractor in St. Louis · Free estimate", "yourbusiness.com")}</div></section>
<section><div class="wrap">
<h2>Recent websites</h2>
<p class="lead">A few sites I’ve built for a builder, a cabinetry studio and an artwork installer. Click through to see them live, or see <a href="/work">all my work</a>.</p>
{b.featured_work(3)}
<p style="margin-top:2.4em"><a class="btn btn-2" href="/work">See all work <span aria-hidden="true">→</span></a></p>
</div></section>
{b.proof_block(h2="How one site did on Google", work=False)}
<section><div class="wrap">
<h2>What I can help with</h2>
<div class="split-serp"><div class="cards stack">
<div class="card"><h3>Websites</h3><p>A site that tells people what you do, where you work and how to reach you. I write the words too, so you don’t have to. Most are live in 1–3 days.</p><p><a href="/websites">Small business websites</a></p></div>
<div class="card"><h3>SEO</h3><p>Monthly work to help you show up for more searches: new pages for each service and area, fixes to the site and your Google Business Profile. You get a report every month.</p><p><a href="/seo">SEO for small businesses</a></p></div>
</div>
{b.where_you_show("deck repair pelham", "yourbusiness.com", "deck-repair-pelham", "Deck repair in Pelham, NH")}</div>
</div></section>
{b.steps_block()}
<section><div class="wrap">
<h2>Based in South Africa?</h2>
<p class="lead">Pick your city to see rand pricing and more about working together.</p>
{chips(O.FOOTER_WEB + O.FOOTER_SEO)}
</div></section>
<section class="band"><div class="wrap split">
<img src="/assets/img/site/matthew-rissik.webp" width="480" height="640" alt="Matthew Rissik, smiling with arms crossed, in front of vineyards and mountains" loading="lazy" decoding="async">
<div><h2>Who you’ll work with</h2>
<p>I’m Matthew Rissik, and I run Renovo Studio from Cape Town. I’m your point of contact from the first message until your site is live, and I bring in specialists when a project needs them.</p>
<p>I’ve built websites and done SEO for businesses in South Africa and the US, from builders and roofers to a dental practice and a logistics company. You can see them on <a href="/work">the work page</a>.</p>
<p><a href="/about">More about me</a></p></div>
</div></section>
{b.faq_block(home_faqs, "Common questions")}
{b.cta_band("Ready to get started?", "Tell me what you do and where you work, and I’ll get back to you with a quote and a date.")}'''
    out.append({"path": "/", "file": "index.html", "title": "Websites and SEO for Small Businesses | Renovo Studio",
                "description": "Websites and SEO for small businesses in South Africa and the US. Most sites are live in 1–3 days, with a fixed price agreed before any work starts.",
                "h1": "Websites and SEO for small businesses that want more calls", "og_title": "Websites and SEO for small businesses",
                "trail": [("Home", "/")], "faqs": home_faqs, "body": home, "keyword": "websites and seo for small businesses", "priority": "1.0",
                "service": {"name": "Website design", "type": "Website design"}})

    # ------------------------------------------------------------------ websites
    web_faqs = [
        ("How much does a website cost?",
         "It depends on how many pages you need. Tell me what you offer and where, and I’ll come back with a fixed price before any work starts. If you’re in South Africa, rand pricing is on the city pages: " + za_web + "."),
        ("How can it be done in 1–3 days?",
         "A small business site doesn’t need months. Once you’ve told me what you do and where, I can get on with it. Bigger projects usually drag because of back-and-forth, not the build itself."),
        ("What do I need to send you?",
         "Just the basics: what you do, where you work, how customers should contact you, and any photos or a logo you have. I’ll write the text. No photos yet? That’s fine, we can work around it."),
        ("Will my site show up on Google?",
         "I build every site so Google can understand it, with a page for each service and the areas you cover. I can’t promise a ranking, but your site will be set up properly from day one. If you want to show up for more searches later, have a look at [SEO](/seo)."),
        ("Is hosting included?",
         "Yes. Hosting is free for as long as your site is with me. I set it up as part of the build, so your site goes live the day it’s finished."),
        ("Do we need to meet?",
         "No. We can do everything over WhatsApp, email or a video call, and you’ll see the site before it goes live."),
    ]
    websites = f'''<section class="hero"><div class="wrap hero-grid"><div>
<p class="eyebrow">Websites</p>
<h1>Small business websites, live in 1–3 days</h1>
<p class="lede">Your website should tell people what you do, show them your work and make it easy to call you. I build sites that do that, write all the words for you, and have most of them live within 1–3 days.</p>
{facts(O.INTL_WEB_FACTS)}
{b.cta_buttons()}
{b.person_chip()}
</div>{b.search_sketch("kitchen remodel needham", "Kitchen remodelling in Needham · Free quote", "yourbusiness.com")}</div></section>
<section><div class="wrap">
<h2>Websites I’ve built</h2>
{b.featured_work(2)}
<p style="margin-top:2.4em"><a class="btn btn-2" href="/work">See all work <span aria-hidden="true">→</span></a></p>
</div></section>
<section class="band"><div class="wrap narrow">
<h2>How many pages do you need?</h2>
<p>It mostly comes down to how many services you offer. Here’s a rough guide.</p>
<div class="table-wrap"><table><thead><tr><th scope="col">If you…</th><th scope="col">You’ll need</th><th scope="col">Why</th></tr></thead><tbody>
<tr><th scope="row">Offer one or two services</th><td>3–5 pages</td><td>Home, about, services and contact is enough.</td></tr>
<tr><th scope="row">Offer three or more services</th><td>Up to 10 pages</td><td>Each service gets its own page, so it can show up in its own searches.</td></tr>
<tr><th scope="row">Work in several areas or towns</th><td>Up to 10 pages</td><td>There’s room to mention the areas you cover where it counts.</td></tr>
<tr><th scope="row">Need a shop, bookings or more than 10 pages</th><td>A custom quote</td><td>You still get a fixed price before I start.</td></tr>
</tbody></table></div>
<h2>What every site includes</h2>
<ul><li><strong>A clear first line.</strong> Visitors know straight away what you do and where you work.</li>
<li><strong>Call and WhatsApp buttons on every page,</strong> since most people will find you on their phone.</li>
<li><strong>Your work up front:</strong> photos of real jobs, the areas you cover and reviews if you have them.</li>
<li><strong>The words, written for you,</strong> based on what your customers search for.</li>
<li><strong>Free hosting</strong> for as long as your site is with me, set up so the site is live the day it’s finished.</li></ul>
</div></section>
{b.steps_block()}
{b.faq_block(web_faqs, "Common questions about websites")}
<section><div class="wrap"><h2 class="h3">Website design in South Africa</h2>{chips(O.FOOTER_WEB)}</div></section>
{b.cta_band("Let’s get your website started", "Tell me a bit about your business and I’ll send you a quote and a date.")}'''
    out.append({"path": "/websites", "file": "websites.html", "title": "Small Business Websites · Live in 1–3 Days | Renovo Studio",
                "description": "Small business websites that tell people what you do and make it easy to call you. Words written for you, a fixed price upfront, live in 1–3 days.",
                "h1": "Small business websites, live in 1–3 days", "trail": [("Home", "/"), ("Websites", "/websites")], "faqs": web_faqs,
                "nav": "/websites", "body": websites, "keyword": "small business websites", "priority": "0.9",
                "service": {"name": "Small business website design", "type": "Website design"}})

    # ------------------------------------------------------------------ seo
    seo_faqs = [
        ("How long does SEO take?",
         "Usually a few months. Google can find a new page within days, but moving up for searches other businesses want takes steady work. Your monthly report shows what’s been done in the meantime."),
        ("How much does SEO cost?",
         "It depends on how many services and areas you want to cover. You’ll get a monthly price before we start. South African businesses can see rand pricing on the city pages: " + za_seo + "."),
        ("Can you guarantee I’ll rank first?",
         "No. Google decides rankings, so anyone promising a specific position is guessing. What I can promise is the work itself: new pages, fixes and a report every month."),
        ("Should I do SEO or Google Ads?",
         "Ads put you at the top straight away, but they stop as soon as you stop paying. SEO takes longer, and the pages keep working for you afterwards. Some businesses run ads while their SEO builds up."),
        ("Can you work on my existing website?",
         "Usually, yes. I’ll take a look first and tell you what I’d fix. If the site itself is holding you back, I’ll tell you that too, since sometimes a rebuild costs less than patching an old site."),
    ]
    seo_body = f'''<section class="hero"><div class="wrap hero-grid"><div>
<p class="eyebrow">SEO</p>
<h1>SEO for small businesses</h1>
<p class="lede">SEO helps more of the right people find you on Google. Each month I add pages for the services and areas you want to be found for, fix anything holding the site back and keep your Google Business Profile up to date. Then I send you a report showing what was done.</p>
{facts(O.INTL_SEO_FACTS)}
{b.cta_buttons("Ask me about SEO")}
{b.person_chip()}
</div>{b.search_sketch("physio rondebosch", "Physiotherapist in Rondebosch · Book online")}</div></section>
{b.proof_block(h2="How one site did on Google", work=False)}
<section><div class="wrap split-serp">
<div><h2>What I do each month</h2>
<h3>Pages for the searches you’re missing</h3>
<p>Most small business sites have a single services page. But people search for one thing in one place, like “geyser repairs Bryanston” or “deck repair Pelham”. A page written for that search stands a much better chance of showing up.</p>
<h3>Fixes to the site</h3>
<p>Slow pages, broken links, missing titles and pages Google can’t read properly. It isn’t glamorous, but it’s often what keeps a good site off the first page.</p>
<h3>Your Google Business Profile</h3>
<p>That’s the listing that appears in the map results. I keep it complete, consistent with your website and regularly updated.</p>
<h3>A report you can actually read</h3>
<p>Each month you get a short summary of what I did, which pages went live and what Google Search Console is showing. Plain English, no jargon.</p>
</div>
{b.where_you_show()}</div></section>
{b.steps_block("How it works", O.SEO_STEPS)}
{b.faq_block(seo_faqs, "Common questions about SEO")}
<section><div class="wrap"><h2 class="h3">SEO in South Africa</h2>{chips(O.FOOTER_SEO)}</div></section>
{b.cta_band("Not sure where to start?", "Send me your website and I’ll tell you what I’d work on first and what it would cost each month.", "Ask me about SEO")}'''
    out.append({"path": "/seo", "file": "seo.html", "title": "SEO for Small Businesses · Monthly SEO | Renovo Studio",
                "description": "SEO for small businesses: new pages for your services and areas, fixes to your site, your Google Business Profile and a clear report every month.",
                "h1": "SEO for small businesses", "trail": [("Home", "/"), ("SEO", "/seo")], "faqs": seo_faqs,
                "nav": "/seo", "body": seo_body, "keyword": "seo for small businesses", "priority": "0.9",
                "service": {"name": "SEO for small businesses", "type": "Search engine optimisation"}})

    # ------------------------------------------------------------------ work
    work = f'''<section class="hero"><div class="wrap narrow">
<p class="eyebrow">Work</p>
<h1>Websites I’ve built</h1>
<p class="lede">Builders, roofers, a dental practice, an artwork installer, logistics companies and more, in South Africa and the US. Here are some recent projects.</p>
{b.cta_buttons()}
</div></section>
<section><div class="wrap">
<h2>Recent projects</h2>
{b.featured_work()}
</div></section>
{b.proof_block(h2="How one site did on Google", work=False)}
<section><div class="wrap">
<h2>All projects</h2>
<p class="lead">Click through to see the ones that are live.</p>
{b.work_tiles()}
</div></section>
<section><div class="wrap narrow">
<h2>More of my work</h2>
<p>You’ll find more projects, including case studies, on my personal site, <a href="https://matthewrissik.com/projects" target="_blank" rel="noopener">matthewrissik.com</a>.</p>
</div></section>
{b.cta_band("Want your business here next?", "Tell me what you do and where you work, and I’ll send you a quote.")}'''
    out.append({"path": "/work", "file": "work.html", "title": "Website Design Portfolio | Renovo Studio",
                "description": "Website design portfolio from Renovo Studio: sites for builders, roofers, a dental practice, an artwork installer and more, in South Africa and the US.",
                "h1": "Websites I’ve built", "trail": [("Home", "/"), ("Work", "/work")], "nav": "/work",
                "body": work, "keyword": "website design portfolio", "priority": "0.8"})

    # ------------------------------------------------------------------ about
    about = f'''<section class="hero"><div class="wrap split">
<img src="/assets/img/site/matthew-rissik.webp" width="480" height="640" alt="Matthew Rissik, smiling with arms crossed, in front of vineyards and mountains" fetchpriority="high">
<div><p class="eyebrow">About</p>
<h1>Matthew Rissik, founder of Renovo Studio</h1>
<p class="lede">I’m Matthew Rissik, and I run Renovo Studio from Cape Town. I design websites and do SEO for small businesses in South Africa and abroad.</p>
<h2>How I work</h2>
<p>You’ll deal with me from the first message until your site goes live, and I bring in specialists when a project needs them. You’ll know the price before any work starts, and you’ll see the site before it goes live.</p>
<p>I work with clients across South Africa and in the US, mostly over WhatsApp, email and video calls.</p>
<h2>What you can expect</h2>
<ul><li>A fixed price before anything starts.</li><li>Honest advice, even if it means doing less.</li><li>No made-up reviews or numbers on your site.</li><li>No promises about rankings, because Google decides those.</li></ul>
<h2>Before Renovo</h2>
<p>I’ve built websites and done SEO for businesses in South Africa and the US. Some of them are on <a href="/work">the work page</a>. The full list, with case studies, is on <a href="https://matthewrissik.com" target="_blank" rel="noopener">matthewrissik.com</a>, and you can also find me on <a href="https://www.linkedin.com/in/matthew-rissik/" target="_blank" rel="noopener">LinkedIn</a>.</p>
{b.cta_buttons()}
</div></div></section>'''
    out.append({"path": "/about", "file": "about.html", "title": "About Matthew Rissik · Renovo Studio, Cape Town",
                "description": "Matthew Rissik runs Renovo Studio from Cape Town, designing websites and doing SEO for small businesses in South Africa and abroad.",
                "h1": "Matthew Rissik, founder of Renovo Studio", "trail": [("Home", "/"), ("About", "/about")], "nav": "/about",
                "body": about, "keyword": "matthew rissik", "priority": "0.6", "page_type": "AboutPage"})

    # ------------------------------------------------------------------ contact
    wa = b.wa_link()
    wa_line = f'<p><a class="btn btn-wa" href="{esc(wa)}" target="_blank" rel="noopener">{b.ICON_WA}WhatsApp me</a></p>' if wa else ""
    contact = f'''<section class="hero"><div class="wrap split">
<div><p class="eyebrow">Get started</p>
<h1>Get your website started</h1>
<p class="lede">Tell me what your business does, where you work and how customers should reach you. I’ll get back to you with a quote and a date.</p>
{wa_line}
<p>Or email me at <a href="mailto:{O.EMAIL}">{O.EMAIL}</a>.</p>
{b.person_chip()}
<h2 class="h3" style="margin-top:1.6em">What happens next</h2>
<ol>{"".join(f"<li><strong>{esc(a)}.</strong> {esc(c)}</li>" for a, c in O.STEPS)}</ol>
</div>
<form class="form" id="start" action="mailto:{O.EMAIL}" method="post" enctype="text/plain">
<label>Your name<input name="name" autocomplete="name" required></label>
<label>Business name<input name="business" autocomplete="organization"></label>
<label>What you do and where<textarea name="about" required placeholder="e.g. Plumber in Pretoria East and Centurion"></textarea></label>
<label>What you need<select name="size"><option>A website (3–5 pages)</option><option>A website (up to 10 pages)</option><option>A bigger website</option><option>SEO for my existing website</option><option>Not sure yet</option></select></label>
<label>Your phone or email<input name="reply" required autocomplete="email"></label>
<button class="btn" type="submit">{esc(O.CTA)} <span aria-hidden="true">→</span></button>
<p class="small">This opens your email app with your message filled in. Nothing is stored on this website.</p>
</form>
</div></section>'''
    js = ("document.getElementById('start').addEventListener('submit',function(e){e.preventDefault();var f=e.target,v=function(n){return f.elements[n].value};"
          "var body='Name: '+v('name')+'\\nBusiness: '+v('business')+'\\nWhat we do and where: '+v('about')+'\\nNeed: '+v('size')+'\\nReply to: '+v('reply');"
          f"location.href='mailto:{O.EMAIL}?subject='+encodeURIComponent('Website enquiry: '+(v('business')||v('name')))+'&body='+encodeURIComponent(body);}});")
    out.append({"path": "/contact", "file": "contact.html", "title": "Get Your Website Started | Renovo Studio",
                "description": "Get your website started with Renovo Studio. Tell me what you do and where you work, and I’ll get back to you with a quote and a date.",
                "h1": "Get your website started", "trail": [("Home", "/"), ("Get started", "/contact")], "body": contact, "js": js,
                "priority": "0.7", "page_type": "ContactPage"})

    # ------------------------------------------------------------------ privacy
    privacy = f'''<section><div class="wrap narrow prose">
<h1>Privacy</h1>
<p>Last updated {b.fmt_date("2026-12-13")}.</p>
<p>Renovo Studio is run by Matthew Rissik in Cape Town. This page explains what happens to your information when you use this website, in line with South Africa’s Protection of Personal Information Act (POPIA).</p>
<h2>What this website collects</h2>
<p>This website doesn’t use cookies, analytics or advertising trackers. The enquiry form doesn’t send anything to this website: it opens your own email app with your message filled in, and you decide whether to send it.</p>
<p>The website is hosted by Vercel, which keeps standard server logs (such as IP addresses and the pages requested) to run and protect the service.</p>
<h2>When you message me</h2>
<p>If you email or WhatsApp me, I use what you send only to reply and to quote or do the work you ask for. I don’t sell it or share it, except with someone who helps deliver your project, and only what they need.</p>
<h2>Your rights</h2>
<p>You can ask what information I hold about you, ask me to correct it, or ask me to delete it. Email <a href="mailto:{O.EMAIL}">{O.EMAIL}</a>.</p>
</div></section>'''
    out.append({"path": "/privacy", "file": "privacy.html", "title": "Privacy | Renovo Studio",
                "description": "How Renovo Studio handles your information: no cookies or analytics on this website, and enquiries used only to reply and quote, in line with POPIA.",
                "h1": "Privacy", "trail": [("Home", "/"), ("Privacy", "/privacy")], "body": privacy, "noindex": True})

    # ------------------------------------------------------------------ guides index
    items = "".join(
        f'<li class="card"><h2 class="h3"><a href="{p["path"]}">{esc(p["h1"])}</a></h2><p>{esc(p["summary"])}</p><p class="small">Updated {b.fmt_date(p["post"]["updated"])}</p></li>'
        for p in posts)
    guides = f'''<section class="hero"><div class="wrap narrow">
<p class="eyebrow">Guides</p>
<h1>Guides for South African business owners</h1>
<p class="lede">Plain answers to the questions people ask before they pay for a website: what it costs, how long it takes and why it isn’t showing on Google.</p>
<ul class="post-list">{items}</ul>
</div></section>'''
    out.append({"path": "/blog", "file": "blog.html", "title": "Website Guides for South African Businesses | Renovo Studio",
                "description": "Guides for South African business owners: website costs, domains, hosting and getting found on Google, written by Matthew Rissik of Renovo Studio.",
                "h1": "Guides for South African business owners", "trail": [("Home", "/"), ("Guides", "/blog")], "nav": "/blog",
                "body": guides, "priority": "0.6", "page_type": "CollectionPage"})

    # ------------------------------------------------------------------ 404
    nf = f'''<section class="hero"><div class="wrap narrow">
<h1>That page isn’t here</h1>
<p class="lede">It may have moved when the site was rebuilt. These are the pages most people want:</p>
<ul class="chips"><li><a href="/">Home</a></li><li><a href="/websites">Websites</a></li><li><a href="/seo">SEO</a></li><li><a href="/work">Work</a></li><li><a href="/contact">Get started</a></li></ul>
</div></section>'''
    out.append({"path": "/404", "file": "404.html", "title": "Page Not Found | Renovo Studio", "description": "This page isn’t here. It may have moved when the site was rebuilt. Find Renovo Studio’s websites, SEO, work and contact pages instead, all linked below.",
                "h1": "That page isn’t here", "trail": [], "body": nf, "noindex": True})
    return out
