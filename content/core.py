"""Core pages: home, websites, SEO, work, about, contact, privacy, guides index, 404.

These pages are read by businesses anywhere, so they carry no prices. Rand prices live on the
South African city landing pages (content/landing/*.py, market "za")."""
from content import offer as O


def pages(b, posts: list[dict]) -> list[dict]:
    md, esc, inline = b.md, b.esc, b.inline
    out = []

    def chips(items):
        return '<ul class="chips">' + "".join(f'<li><a href="/{s}">{esc(n)}</a></li>' for s, n in items) + "</ul>"

    web_cities = [(s, n) for s, n in O.FOOTER_WEB if "wordpress" not in s]
    za_price_line = ("Based in South Africa? The rand prices are on the city pages: "
                     + ", ".join(f"[{n.split()[-1]}](/{s})" for s, n in web_cities) + ".")

    # ------------------------------------------------------------------ home
    home_faqs = [
        ("How much does a website cost?",
         "It depends on how many pages you need. A small site is home, about, services and contact. A bigger one gives each service its own page. Either way you get a fixed price before any work starts. " + za_price_line),
        ("How long does it take to build?",
         "1–3 days for most small business websites. The clock starts once I have what I need from you: what you do, where you work and how people should reach you. Photos and a logo help, but they aren’t required to start."),
        ("Will my website show up on Google?",
         "Nobody can promise a ranking, and I’d be wary of anyone who does. I build each site the way Google reads it, with a page per service and your areas written out. If you want to show up for more searches after launch, that’s what [SEO](/seo) is for."),
        ("Is hosting included?",
         "I set up hosting as part of the build, so your site is live the day it’s ready. You don’t need to find a host or deal with server settings. The monthly hosting fee is in your quote."),
        ("Do you only work with businesses in South Africa?",
         "No. I’m based in Cape Town and work with businesses in South Africa and abroad, including contractors and service firms in the US. We talk on a call, email or WhatsApp, so where you are doesn’t change how the project runs."),
    ]
    home = f'''<section class="hero"><div class="wrap hero-grid"><div>
<p class="eyebrow">Renovo Studio · Cape Town</p>
<h1>Websites and SEO for small businesses</h1>
<p class="lede">I design websites and do SEO for service businesses: contractors, clinics, trades and professional firms, in South Africa and abroad. Most sites go live in 1–3 days, at a fixed price agreed before any work starts.</p>
<ul class="facts">{"".join(f"<li>{inline(f)}</li>" for f in O.INTL_WEB_FACTS)}</ul>
{b.cta_buttons()}
{b.person_chip()}
</div>{b.search_sketch("roofer st louis", "Roofing contractor in St. Louis · Free estimate", "yourbusiness.com")}</div></section>
<section><div class="wrap">
<h2>Selected work</h2>
<p class="lead">A few recent websites, shown as they look today. The rest are on <a href="/work">the work page</a>.</p>
{b.featured_work(3)}
<p style="margin-top:2.4em"><a class="btn btn-2" href="/work">See all work <span aria-hidden="true">→</span></a></p>
</div></section>
{b.proof_block(h2="What Google shows for one of them", work=False)}
<section><div class="wrap">
<h2>Two things I do</h2>
<div class="cards">
<div class="card"><h3>Websites</h3><p>A website that says what you do, where you work and how to reach you, with a call or message one tap away. Live in 1–3 days.</p><p><a href="/websites">Small business websites</a></p></div>
<div class="card"><h3>SEO</h3><p>Monthly work that gets your site shown for more of the searches your customers make: new service pages, technical fixes and your Google Business Profile, with a report each month.</p><p><a href="/seo">SEO for small businesses</a></p></div>
</div>
<p class="lead" style="margin-top:1.4em">Most small business websites have the conversion rate of a gym in February. Lots of people sign up in their heads. Nobody comes back. The fix is usually boring: say what you do in the first line, and make calling you a single tap.</p>
</div></section>
<section class="tight"><div class="wrap narrow">
{b.at_a_glance([("Build time", "1–3 days for most small business websites"), ("Price", "Fixed, agreed before any work starts"), ("Hosting", "Set up for you as part of the build"), ("SEO", "Monthly, with a report you can read"), ("Where", "Based in Cape Town, working with businesses in South Africa and abroad")], "Renovo Studio at a glance")}
</div></section>
{b.steps_block()}
<section><div class="wrap">
<h2>In South Africa? Pick your city</h2>
<p class="lead">Each city page has the rand prices, how people search there, the areas I write into your pages and questions from businesses nearby.</p>
{chips(O.FOOTER_WEB + O.FOOTER_SEO)}
</div></section>
<section class="band"><div class="wrap split">
<img src="/assets/img/site/matthew-rissik.webp" width="480" height="640" alt="Matthew Rissik, smiling with arms crossed, in front of vineyards and mountains" loading="lazy" decoding="async">
<div><h2>Who builds your website</h2>
<p>I’m Matthew Rissik. I run Renovo Studio from Cape Town. I lead every project, from the first message to the day your site goes live, and I bring in specialists when a job needs them.</p>
<p>I’ve built websites and done SEO for businesses in South Africa and the US: builders, roofers, a dental practice, an artwork installer, logistics companies and more. They’re on <a href="/work">the work page</a>.</p>
<p><a href="/about">More about me</a></p></div>
</div></section>
{b.faq_block(home_faqs, "Questions before you start")}
{b.cta_band("Tell me about your business", "What you do, where you work and how people should reach you. I’ll come back with the size that fits and a fixed price, before anything starts.")}'''
    out.append({"path": "/", "file": "index.html", "title": "Websites and SEO for Small Businesses | Renovo Studio",
                "description": "Websites and SEO for small businesses in South Africa and abroad, from Cape Town. Built in 1–3 days at a fixed price agreed before any work starts.",
                "h1": "Websites and SEO for small businesses", "og_title": "Websites and SEO for small businesses",
                "trail": [("Home", "/")], "faqs": home_faqs, "body": home, "keyword": "websites and seo for small businesses", "priority": "1.0",
                "service": {"name": "Website design", "type": "Website design"}})

    # ------------------------------------------------------------------ websites
    web_faqs = [
        ("What does a website cost?",
         "A fixed price, agreed before any work starts. It depends on how many pages you need, so tell me what you sell and where, and I’ll come back with the size that fits and the number. " + za_price_line),
        ("How can you build a website in 1–3 days?",
         "Because it’s a short brief, not a committee. You tell me what you do, where you work and how people should reach you, and I build it. Most of the waiting on bigger projects is emails going back and forth."),
        ("What do I need to send you?",
         "What you do, where you work, how people should reach you, and any photos or logo you already have. You don’t need to write the words. If you don’t have photos yet, tell me and we’ll work around it."),
        ("Will my website show up on Google?",
         "Nobody can promise a ranking. I build the site the way Google reads it, with a page per service and your areas written out, so it has a fair chance from day one. If you want to push harder after launch, that’s what [SEO](/seo) is for."),
        ("Is hosting included?",
         "I set up hosting as part of the build, so your site is live the day it’s ready. You don’t need to find a host or deal with server settings. The monthly hosting fee is in your quote."),
        ("Do we need to meet in person?",
         "No. I’m in Cape Town and work with businesses in South Africa and abroad. We talk on a call, email or WhatsApp, and you see the site before it goes live."),
    ]
    websites = f'''<section class="hero"><div class="wrap hero-grid"><div>
<p class="eyebrow">Websites</p>
<h1>Small business websites, live in 1–3 days</h1>
<p class="lede">A website that says what you do, where you work and how to reach you, built in 1–3 days at a fixed price agreed before any work starts. For service businesses in South Africa and abroad.</p>
<ul class="facts">{"".join(f"<li>{inline(f)}</li>" for f in O.INTL_WEB_FACTS)}</ul>
{b.cta_buttons()}
{b.person_chip()}
</div>{b.search_sketch("kitchen remodel needham", "Kitchen remodelling in Needham · Free quote", "yourbusiness.com")}</div></section>
<section><div class="wrap">
<h2>Websites I’ve built</h2>
{b.featured_work(2)}
<p style="margin-top:2.4em"><a class="btn btn-2" href="/work">See all work <span aria-hidden="true">→</span></a></p>
</div></section>
<section class="band"><div class="wrap narrow">
<h2>Which size do you need?</h2>
<p>Pick by how many things you sell, not how big your business feels. Every size gets a fixed price before I start.</p>
<div class="table-wrap"><table><thead><tr><th scope="col">If you…</th><th scope="col">Pick</th><th scope="col">Why</th></tr></thead><tbody>
<tr><th scope="row">Offer one or two services</th><td>3–5 pages</td><td>Home, about, services and contact covers it.</td></tr>
<tr><th scope="row">Offer three or more services</th><td>Up to 10 pages</td><td>Each service gets its own page, so each one can show up for its own search.</td></tr>
<tr><th scope="row">Work in several areas or towns</th><td>Up to 10 pages</td><td>Room to name the areas you cover on the pages that matter.</td></tr>
<tr><th scope="row">Need a shop, bookings or more than 10 pages</th><td>Custom quote</td><td>Fixed price before I start.</td></tr>
</tbody></table></div>
<p class="small">{inline(za_price_line)}</p>
<h2>What goes on the pages</h2>
<p>Every site I build gets four things right, because they’re what decide whether a visitor calls you or the next result.</p>
<ol><li><strong>What you do and where, in the first line.</strong> Someone searching “roofer St. Louis” should know in three seconds they’re in the right place.</li>
<li><strong>A call or message button on every screen.</strong> Most people find you on a phone. Getting hold of you should be one tap.</li>
<li><strong>Proof before the sales pitch.</strong> Photos of real jobs, the areas you cover, reviews when you have them.</li>
<li><strong>A page per service</strong> on the 10 page site. One page for everything usually shows up for nothing.</li></ol>
</div></section>
{b.steps_block()}
{b.faq_block(web_faqs, "Questions about websites")}
<section><div class="wrap"><h2 class="h3">Website design in South African cities</h2>{chips(O.FOOTER_WEB)}</div></section>
{b.cta_band("Get your website started", "Tell me what your business does and where you work. I’ll come back with the size that fits and a fixed price.")}'''
    out.append({"path": "/websites", "file": "websites.html", "title": "Small Business Websites · Live in 1–3 Days | Renovo Studio",
                "description": "Small business websites built in 1–3 days at a fixed price agreed before any work starts, for service businesses in South Africa and abroad.",
                "h1": "Small business websites, live in 1–3 days", "trail": [("Home", "/"), ("Websites", "/websites")], "faqs": web_faqs,
                "nav": "/websites", "body": websites, "keyword": "small business websites", "priority": "0.9",
                "service": {"name": "Small business website design", "type": "Website design"}})

    # ------------------------------------------------------------------ seo
    seo_cities = ", ".join(f"[{n.replace('SEO ', '')}](/{s})" for s, n in O.FOOTER_SEO)
    seo_faqs = [
        ("How long does SEO take?",
         "Months, not weeks. Google can pick up a new page within days, but climbing for a search other businesses want takes steady work over several months. You’ll see what was done each month in the report, so you’re never waiting in the dark."),
        ("How much does SEO cost?",
         "It depends on how many pages and areas you need covered. I tell you the monthly price before anything starts, so there are no surprises on the invoice. South African businesses can see the rand prices on the city pages: " + seo_cities + "."),
        ("Do you guarantee rankings?",
         "Quite simply, no. Google decides the rankings, and anyone who guarantees one is guessing or planning to rank you for a search nobody makes. What I can promise is the work: the pages, the fixes and the report, every month."),
        ("Should I do SEO or Google Ads?",
         "Ads put you at the top today and stop the day you stop paying. SEO is slower, and the pages keep working after the work is done. Plenty of businesses run ads while SEO catches up."),
        ("Can you do SEO on my existing website?",
         "Usually, yes. I look at the site first and tell you what I’d fix. If the site itself is the problem, I’ll say so, and a rebuild may cost less than patching it."),
    ]
    seo_body = f'''<section class="hero"><div class="wrap hero-grid"><div>
<p class="eyebrow">SEO</p>
<h1>SEO for small businesses</h1>
<p class="lede">SEO is monthly work that gets your website shown for more of the searches your customers make. Each month I build service and area pages, fix what slows Google down, keep your Google Business Profile active, and send you a report.</p>
<ul class="facts">{"".join(f"<li>{inline(f)}</li>" for f in O.INTL_SEO_FACTS)}</ul>
{b.cta_buttons("Ask me about SEO")}
{b.person_chip()}
</div>{b.search_sketch("physio rondebosch", "Physiotherapist in Rondebosch · Book online")}</div></section>
<section class="tight"><div class="wrap narrow">
{b.at_a_glance([("Each month", "New service and area pages, technical fixes, Google Business Profile updates"), ("Report", "Every month: what was done, and what Google Search Console shows"), ("Price", "Monthly, agreed before anything starts"), ("Rankings", "Not promised. The work is."), ("Where", "Businesses in South Africa and abroad, run from Cape Town")], "What monthly SEO includes")}
</div></section>
{b.proof_block(h2="What SEO looked like for a client", work=False, intro="Silver Solutions had a website redesign with SEO built in. These are its Google Search Console numbers over 16 months. Impressions are how often Google showed the site. Clicks are people who came through.")}
<section><div class="wrap narrow">
<h2>What gets done each month</h2>
<h3>Pages for the searches you’re missing</h3>
<p>Most small business sites have one services page. People search for one service in one area, like “geyser repairs Bryanston” or “deck repair Pelham”. A page built for that search has a chance. A page that lists eleven services doesn’t.</p>
<h3>Technical fixes</h3>
<p>Slow pages, broken links, missing titles, pages Google can’t read. Dull work, and it’s often the reason good pages sit on page five.</p>
<h3>Your Google Business Profile</h3>
<p>The listing that shows in the map box. I keep it filled in, matched to your website, and active, so Google sees a business that’s open and paying attention.</p>
<h3>A report you can read</h3>
<p>Every month: what I did, which pages went live, and what Google Search Console shows. No 30-slide deck. If a report needs a table of contents, it isn’t a report.</p>
</div></section>
{b.steps_block("How SEO with me works", O.SEO_STEPS)}
{b.faq_block(seo_faqs, "Questions about SEO")}
<section><div class="wrap"><h2 class="h3">SEO in South Africa</h2>{chips(O.FOOTER_SEO)}</div></section>
{b.cta_band("Ask me what I’d fix first", "Send me your website address. I’ll tell you what I’d fix first and the monthly price, before anything starts.", "Ask me about SEO")}'''
    out.append({"path": "/seo", "file": "seo.html", "title": "SEO for Small Businesses · Monthly Work You Can See",
                "description": "Monthly SEO for small businesses: new service and area pages, technical fixes, Google Business Profile and a plain report, at a price agreed first.",
                "h1": "SEO for small businesses", "trail": [("Home", "/"), ("SEO", "/seo")], "faqs": seo_faqs,
                "nav": "/seo", "body": seo_body, "keyword": "seo for small businesses", "priority": "0.9",
                "service": {"name": "SEO for small businesses", "type": "Search engine optimisation"}})

    # ------------------------------------------------------------------ work
    work = f'''<section class="hero"><div class="wrap narrow">
<p class="eyebrow">Work</p>
<h1>Websites I’ve built</h1>
<p class="lede">Websites for builders, roofers, a dental practice, an artwork installer, logistics companies and more, in South Africa and the US. The first few are shown as they look today. Where I have Google Search Console numbers, they’re below with the dates.</p>
{b.cta_buttons()}
</div></section>
<section><div class="wrap">
<h2>Selected work</h2>
{b.featured_work()}
</div></section>
{b.proof_block(h2="What Google shows for one of them", work=False, intro="Silver Solutions is the one with 16 months of Search Console data. Impressions are how often Google showed the site. Clicks are people who came through. They’re not sales figures.")}
<section><div class="wrap">
<h2>All websites</h2>
<p class="lead">Every website project, with a link to the live site where it’s still up.</p>
{b.work_tiles()}
</div></section>
<section><div class="wrap narrow">
<h2>More of my work</h2>
<p>My personal site, <a href="https://matthewrissik.com/projects" target="_blank" rel="noopener">matthewrissik.com</a>, has the full list, including case studies with numbers.</p>
</div></section>
{b.cta_band("Want yours on this page?", "Tell me what your business does and where you work. I’ll come back with the size that fits and a fixed price.")}'''
    out.append({"path": "/work", "file": "work.html", "title": "Website Design Portfolio | Renovo Studio",
                "description": "Website design portfolio from Renovo Studio: builders, roofers, a dental practice, an artwork installer and more, in South Africa and the US.",
                "h1": "Websites I’ve built", "trail": [("Home", "/"), ("Work", "/work")], "nav": "/work",
                "body": work, "keyword": "website design portfolio", "priority": "0.8"})

    # ------------------------------------------------------------------ about
    about = f'''<section class="hero"><div class="wrap split">
<img src="/assets/img/site/matthew-rissik.webp" width="480" height="640" alt="Matthew Rissik, smiling with arms crossed, in front of vineyards and mountains" fetchpriority="high">
<div><p class="eyebrow">About</p>
<h1>Matthew Rissik, founder of Renovo Studio</h1>
<p class="lede">I’m Matthew Rissik. I design websites and do SEO for small businesses through Renovo Studio, from Cape Town. Most sites go live in 1–3 days.</p>
<h2>How I work</h2>
<p>I lead every project, from the first message to the day your site goes live, and I bring in specialists when a job needs them. You get a fixed price before any work starts, and you see the site before it’s live.</p>
<p>I work with businesses in South Africa and abroad. We talk on a call, email or WhatsApp. Nobody has to drive across town for a meeting about a meeting.</p>
<h2>What I won’t do</h2>
<ul><li>Promise you a ranking. Google decides those.</li><li>Put reviews or numbers on your site that didn’t happen.</li><li>Send you a proposal with a table of contents.</li></ul>
<h2>Before Renovo</h2>
<p>I’ve built websites and done SEO for businesses in South Africa and the US. Some of them are on <a href="/work">the work page</a>. The full list, with case studies, is on <a href="https://matthewrissik.com" target="_blank" rel="noopener">matthewrissik.com</a>, along with <a href="https://www.linkedin.com/in/matthew-rissik/" target="_blank" rel="noopener">my LinkedIn</a>.</p>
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
<p class="lede">Tell me what your business does, where you work and how people should reach you. I’ll reply with the size that fits, a fixed price and when it can go live.</p>
{wa_line}
<p>Or email me directly: <a href="mailto:{O.EMAIL}">{O.EMAIL}</a></p>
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
<p class="small">This opens your email app with the message filled in. Nothing is stored on this website.</p>
</form>
</div></section>'''
    js = ("document.getElementById('start').addEventListener('submit',function(e){e.preventDefault();var f=e.target,v=function(n){return f.elements[n].value};"
          "var body='Name: '+v('name')+'\\nBusiness: '+v('business')+'\\nWhat we do and where: '+v('about')+'\\nNeed: '+v('size')+'\\nReply to: '+v('reply');"
          f"location.href='mailto:{O.EMAIL}?subject='+encodeURIComponent('Website enquiry: '+(v('business')||v('name')))+'&body='+encodeURIComponent(body);}});")
    out.append({"path": "/contact", "file": "contact.html", "title": "Get Your Website Started | Renovo Studio",
                "description": "Get your website started with Renovo Studio: tell me what you do and where, and I’ll reply with the size that fits, a fixed price and a go-live date.",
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
