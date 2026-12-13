"""Core pages: home, websites, SEO, work, about, contact, privacy, guides index, 404."""
from content import offer as O


def pages(b, posts: list[dict]) -> list[dict]:
    md, esc, inline = b.md, b.esc, b.inline
    out = []

    city_chips = '<ul class="chips">' + "".join(
        f'<li><a href="/{s}">{esc(n)}</a></li>' for s, n in O.FOOTER_WEB + O.FOOTER_SEO) + "</ul>"

    # ------------------------------------------------------------------ home
    home_faqs = [
        ("How much does a website cost?",
         "R999 for a 3–5 page website: home, about, services and contact. R1,799 for up to 10 pages, which gives each service its own page. Bigger than that, I quote a fixed price before any work starts."),
        ("How long does it take to build?",
         "1–3 days for a 3–5 page or 10 page website. The clock starts once I have what I need from you: what you do, where you work and how people should reach you. Photos and a logo help, but they aren’t required to start."),
        ("Will my website show up on Google?",
         "Nobody can promise a ranking, and I’d be wary of anyone who does. I build each site the way Google reads it, with a page per service and your areas written out. If you want to show up for more searches after launch, that’s what [SEO](/seo) is for."),
        ("Is hosting included?",
         "Hosting is R49 a month, and I set it up as part of the build, so your site is live the day it’s ready. You don’t need to find a host or deal with server settings."),
        ("Do you only work with Cape Town businesses?",
         "No. I’m based in Cape Town and work with businesses anywhere in South Africa. We talk on WhatsApp, a call or email, so where you are doesn’t change the price or the timeline."),
    ]
    home = f'''<section class="hero"><div class="wrap hero-grid"><div>
<p class="eyebrow">Websites and SEO for South African businesses</p>
<h1>Website design for South African businesses, from R999</h1>
<p class="lede">I build websites for trades, clinics, salons, contractors and professional services across South Africa. A 3–5 page website costs R999, up to 10 pages costs R1,799, and it goes live in 1–3 days.</p>
<ul class="facts">{"".join(f"<li>{inline(f)}</li>" for f in O.WEB_FACTS)}</ul>
{b.cta_buttons()}
{b.person_chip()}
</div>{b.search_sketch("electrician durbanville", "Electrician in Durbanville · Call today")}</div></section>
<section class="tight"><div class="wrap narrow">
{b.at_a_glance([("3–5 page website", "R999 · home, about, services, contact"), ("Up to 10 pages", "R1,799 · room for a page per service"), ("Bigger than 10 pages", "Custom quote, fixed before any work starts"), ("Build time", "1–3 days"), ("Hosting", "R49 a month"), ("Where", "Based in Cape Town, working with businesses anywhere in South Africa")], "Renovo Studio website prices")}
</div></section>
{b.proof_block()}
<section><div class="wrap">
<h2>Two things I do</h2>
<div class="cards">
<div class="card"><h3>Websites</h3><p>A website that says what you do, where you work and how to reach you, with a call or WhatsApp one tap away. R999 or R1,799, live in 1–3 days.</p><p><a href="/websites">Small business websites</a></p></div>
<div class="card"><h3>SEO</h3><p>Monthly work that gets your site shown for more of the searches your customers make: new service pages, technical fixes and your Google Business Profile, with a report each month.</p><p><a href="/seo">SEO for small businesses</a></p></div>
</div>
<p class="lead" style="margin-top:1.4em">Most small business websites have the conversion rate of a gym in February. Lots of people sign up in their heads. Nobody comes back. The fix is usually boring: say what you do in the first line, and make calling you a single tap.</p>
</div></section>
{b.prices_block("Website prices")}
{b.steps_block()}
<section><div class="wrap">
<h2>Website design and SEO in your city</h2>
<p class="lead">Each city page covers how people search there, the areas I write into your pages, and questions from businesses in that city.</p>
{city_chips}
</div></section>
<section class="band"><div class="wrap split">
<img src="/assets/img/site/matthew-rissik.webp" width="480" height="640" alt="Matthew Rissik, smiling with arms crossed, in front of vineyards and mountains" loading="lazy" decoding="async">
<div><h2>Who builds your website</h2>
<p>I’m Matthew Rissik. I run Renovo Studio from Cape Town. I lead every project, from the first message to the day your site goes live, and I bring in specialists when a job needs them.</p>
<p>I’ve built websites and done SEO for businesses in South Africa and the US: logistics companies, a dental practice, an artwork installer, contractors and more. The South African work is on <a href="/work">the work page</a>, with the real numbers where I have them.</p>
<p><a href="/about">More about me</a></p></div>
</div></section>
{b.faq_block(home_faqs, "Questions before you start")}
{b.cta_band("Tell me about your business", "What you do, where you work and how people should reach you. I’ll come back with the size that fits and the price, before anything starts.")}'''
    out.append({"path": "/", "file": "index.html", "title": "Website Design South Africa · From R999 | Renovo Studio",
                "description": "Website design for South African small businesses. 3–5 pages for R999, up to 10 pages for R1,799, built in 1–3 days at a fixed price agreed first.",
                "h1": "Website design for South African businesses, from R999", "og_title": "Websites for South African businesses, from R999",
                "trail": [("Home", "/")], "faqs": home_faqs, "body": home, "keyword": "website design south africa", "priority": "1.0",
                "service": {"name": "Website design", "type": "Website design", "areas": ["South Africa"], "area_type": "Country"}})

    # ------------------------------------------------------------------ websites
    web_faqs = [
        ("Is R999 really the whole price?",
         "Yes, for a 3–5 page website: home, about, services and contact. Up to 10 pages is R1,799. If you need more than that, I quote a fixed price before I start, so you know the number before any work happens."),
        ("How can you build a website in 1–3 days?",
         "Because it’s a short brief, not a committee. You tell me what you do, where you work and how people should reach you, and I build it. Most of the waiting on bigger projects is emails going back and forth."),
        ("What do I need to send you?",
         "What you do, where you work, how people should reach you, and any photos or logo you already have. You don’t need to write the words. If you don’t have photos yet, tell me and we’ll work around it."),
        ("Will my website show up on Google?",
         "Nobody can promise a ranking. I build the site the way Google reads it, with a page per service and your areas written out, so it has a fair chance from day one. If you want to push harder after launch, that’s what [SEO](/seo) is for."),
        ("Is hosting included?",
         "Hosting is R49 a month, and I set it up as part of the build, so your site is live the day it’s ready. You don’t need to find a host or deal with server settings."),
        ("Do we need to meet in person?",
         "No. I’m in Cape Town and work with businesses all over South Africa. We talk on WhatsApp, a call or email, and you see the site before it goes live."),
    ]
    websites = f'''<section class="hero"><div class="wrap hero-grid"><div>
<p class="eyebrow">Websites</p>
<h1>Small business websites, R999 or R1,799</h1>
<p class="lede">A 3–5 page website costs R999. Up to 10 pages costs R1,799. Both are built in 1–3 days, at a fixed price agreed before any work starts, for businesses anywhere in South Africa.</p>
<ul class="facts">{"".join(f"<li>{inline(f)}</li>" for f in O.WEB_FACTS)}</ul>
{b.cta_buttons()}
{b.person_chip()}
</div>{b.search_sketch("salon claremont", "Hair salon in Claremont · Book today")}</div></section>
{b.prices_block("Website prices")}
<section class="band"><div class="wrap narrow">
<h2>Which size do you need?</h2>
<p>Pick by how many things you sell, not how big your business feels.</p>
<div class="table-wrap"><table><thead><tr><th scope="col">If you…</th><th scope="col">Pick</th><th scope="col">Why</th></tr></thead><tbody>
<tr><th scope="row">Offer one or two services</th><td>3–5 pages, R999</td><td>Home, about, services and contact covers it.</td></tr>
<tr><th scope="row">Offer three or more services</th><td>Up to 10 pages, R1,799</td><td>Each service gets its own page, so each one can show up for its own search.</td></tr>
<tr><th scope="row">Work in several areas or towns</th><td>Up to 10 pages, R1,799</td><td>Room to name the areas you cover on the pages that matter.</td></tr>
<tr><th scope="row">Need a shop, bookings or more than 10 pages</th><td>Custom quote</td><td>Fixed price before I start.</td></tr>
</tbody></table></div>
<h2>What goes on the pages</h2>
<p>Every site I build gets four things right, because they’re what decide whether a visitor calls you or the next result.</p>
<ol><li><strong>What you do and where, in the first line.</strong> Someone searching “electrician Bellville” should know in three seconds they’re in the right place.</li>
<li><strong>A call or WhatsApp button on every screen.</strong> Most people find you on a phone. Getting hold of you should be one tap.</li>
<li><strong>Proof before the sales pitch.</strong> Photos of real jobs, the areas you cover, reviews when you have them.</li>
<li><strong>A page per service</strong> on the 10 page site. One page for everything usually shows up for nothing.</li></ol>
</div></section>
{b.proof_block(h2="Websites I’ve built")}
{b.steps_block()}
{b.faq_block(web_faqs, "Questions about websites")}
<section><div class="wrap"><h2 class="h3">Website design in your city</h2><ul class="chips">{"".join(f'<li><a href="/{s}">{esc(n)}</a></li>' for s, n in O.FOOTER_WEB)}</ul></div></section>
{b.cta_band("Get your website started", "Tell me what your business does and where you work. I’ll come back with the size that fits and the price.")}'''
    out.append({"path": "/websites", "file": "websites.html", "title": "Small Business Websites · R999 or R1,799, Live in 1–3 Days",
                "description": "Small business websites in South Africa: 3–5 pages for R999 or up to 10 pages for R1,799, built in 1–3 days at a fixed price agreed before any work.",
                "h1": "Small business websites, R999 or R1,799", "trail": [("Home", "/"), ("Websites", "/websites")], "faqs": web_faqs,
                "nav": "/websites", "body": websites, "keyword": "small business websites", "priority": "0.9",
                "service": {"name": "Small business website design", "type": "Website design", "areas": ["South Africa"], "area_type": "Country"}})

    # ------------------------------------------------------------------ seo
    seo_faqs = [
        ("How long does SEO take?",
         "Months, not weeks. Google can pick up a new page within days, but climbing for a search other businesses want takes steady work over several months. You’ll see what was done each month in the report, so you’re never waiting in the dark."),
        ("How much does SEO cost?",
         "From R600 a month. The exact price depends on how many pages and areas you need covered, and I tell you the monthly price before anything starts. No surprises on the invoice."),
        ("Do you guarantee rankings?",
         "Quite simply, no. Google decides the rankings, and anyone who guarantees one is guessing or planning to rank you for a search nobody makes. What I can promise is the work: the pages, the fixes and the report, every month."),
        ("Should I do SEO or Google Ads?",
         "Ads put you at the top today and stop the day you stop paying. SEO is slower, and the pages keep working after the work is done. Plenty of businesses run ads while SEO catches up."),
        ("Can you do SEO on my existing website?",
         "Usually, yes. I look at the site first and tell you what I’d fix. If the site itself is the problem, I’ll say so, and a rebuild may cost less than patching it."),
    ]
    seo_body = f'''<section class="hero"><div class="wrap hero-grid"><div>
<p class="eyebrow">SEO</p>
<h1>SEO for small businesses in South Africa</h1>
<p class="lede">SEO is monthly work that gets your website shown for more of the searches your customers make. Each month I build service and area pages, fix what slows Google down, keep your Google Business Profile active, and send you a report.</p>
<ul class="facts">{"".join(f"<li>{inline(f)}</li>" for f in O.SEO_FACTS)}</ul>
{b.cta_buttons("Ask me about SEO")}
{b.person_chip()}
</div>{b.search_sketch("physio rondebosch", "Physiotherapist in Rondebosch · Book online")}</div></section>
<section class="tight"><div class="wrap narrow">
{b.at_a_glance([("Each month", "New service and area pages, technical fixes, Google Business Profile updates"), ("Report", "Every month: what was done, and what Google Search Console shows"), ("Price", "From R600 a month, exact price agreed before anything starts"), ("Rankings", "Not promised. The work is."), ("Where", "Businesses anywhere in South Africa, run from Cape Town")], "What monthly SEO includes")}
</div></section>
{b.proof_block(h2="What SEO looked like for a client", work=False, intro="Silver Solutions had a website redesign with SEO built in. These are its Google Search Console numbers over 16 months. Impressions are how often Google showed the site. Clicks are people who came through.")}
<section><div class="wrap narrow">
<h2>What gets done each month</h2>
<h3>Pages for the searches you’re missing</h3>
<p>Most small business sites have one services page. People search for one service in one area, like “geyser repairs Bryanston”. A page built for that search has a chance. A page that lists eleven services doesn’t.</p>
<h3>Technical fixes</h3>
<p>Slow pages, broken links, missing titles, pages Google can’t read. Dull work, and it’s often the reason good pages sit on page five.</p>
<h3>Your Google Business Profile</h3>
<p>The listing that shows in the map box. I keep it filled in, matched to your website, and active, so Google sees a business that’s open and paying attention.</p>
<h3>A report you can read</h3>
<p>Every month: what I did, which pages went live, and what Google Search Console shows. No 30-slide deck. If a report needs a table of contents, it isn’t a report.</p>
</div></section>
{b.steps_block("How SEO with me works", O.SEO_STEPS)}
{b.faq_block(seo_faqs, "Questions about SEO")}
<section><div class="wrap"><h2 class="h3">SEO in your city</h2><ul class="chips">{"".join(f'<li><a href="/{s}">{esc(n)}</a></li>' for s, n in O.FOOTER_SEO)}</ul></div></section>
{b.cta_band("Ask me what I’d fix first", "Send me your website address. I’ll tell you what I’d fix first and what it costs per month, before anything starts.", "Ask me about SEO")}'''
    out.append({"path": "/seo", "file": "seo.html", "title": "SEO for Small Businesses in South Africa · From R600 a Month",
                "description": "Monthly SEO for South African small businesses: new service pages, technical fixes, Google Business Profile and a report. From R600 a month.",
                "h1": "SEO for small businesses in South Africa", "trail": [("Home", "/"), ("SEO", "/seo")], "faqs": seo_faqs,
                "nav": "/seo", "body": seo_body, "keyword": "seo for small businesses", "priority": "0.9",
                "service": {"name": "SEO for small businesses", "type": "Search engine optimisation", "areas": ["South Africa"], "area_type": "Country"}})

    # ------------------------------------------------------------------ work
    work = f'''<section class="hero"><div class="wrap narrow">
<p class="eyebrow">Work</p>
<h1>Websites I’ve built in South Africa</h1>
<p class="lede">Three South African websites: a logistics company, an emergency dental practice and an artwork installer, all live today. Where I have Google Search Console numbers, they’re shown with the dates. They’re not sales figures.</p>
{b.cta_buttons()}
</div></section>
{b.proof_block(h2="South African websites", intro="Silver Solutions is the one with 16 months of Search Console data. Cape Town Dentist and Browns Picture Hanging are shown as they look today.")}
<section><div class="wrap narrow">
<h2>Work for clients outside South Africa</h2>
<p>I’ve also built websites and run campaigns for businesses in the US, from contractors to clinics. Those case studies live on my personal site, <a href="https://matthewrissik.com/projects" target="_blank" rel="noopener">matthewrissik.com</a>.</p>
</div></section>
{b.cta_band("Want yours on this page?", "Tell me what your business does and where you work. R999 or R1,799, live in 1–3 days.")}'''
    out.append({"path": "/work", "file": "work.html", "title": "Website Design Portfolio South Africa | Renovo Studio",
                "description": "South African websites built by Renovo Studio: Silver Solutions Logistics, Cape Town Dentist and Browns Picture Hanging, with real Search Console numbers.",
                "h1": "Websites I’ve built in South Africa", "trail": [("Home", "/"), ("Work", "/work")], "nav": "/work",
                "body": work, "keyword": "website design portfolio south africa", "priority": "0.8"})

    # ------------------------------------------------------------------ about
    about = f'''<section class="hero"><div class="wrap split">
<img src="/assets/img/site/matthew-rissik.webp" width="480" height="640" alt="Matthew Rissik, smiling with arms crossed, in front of vineyards and mountains" fetchpriority="high">
<div><p class="eyebrow">About</p>
<h1>Matthew Rissik, founder of Renovo Studio</h1>
<p class="lede">I’m Matthew Rissik. I design websites and do SEO for South African businesses through Renovo Studio, from Cape Town. Websites start at R999 and go live in 1–3 days.</p>
<h2>How I work</h2>
<p>I lead every project, from the first message to the day your site goes live, and I bring in specialists when a job needs them. You get a fixed price before any work starts, and you see the site before it’s live.</p>
<p>I work with businesses anywhere in South Africa. We talk on WhatsApp, a call or email. Nobody has to drive across town for a meeting about a meeting.</p>
<h2>What I won’t do</h2>
<ul><li>Promise you a ranking. Google decides those.</li><li>Put reviews or numbers on your site that didn’t happen.</li><li>Send you a proposal with a table of contents.</li></ul>
<h2>Before Renovo</h2>
<p>I’ve built websites and done SEO for businesses in South Africa and the US. The South African sites are on <a href="/work">the work page</a>. The US case studies are on <a href="https://matthewrissik.com" target="_blank" rel="noopener">matthewrissik.com</a>, along with <a href="https://www.linkedin.com/in/matthew-rissik/" target="_blank" rel="noopener">my LinkedIn</a>.</p>
{b.cta_buttons()}
</div></div></section>'''
    out.append({"path": "/about", "file": "about.html", "title": "About Matthew Rissik · Renovo Studio, Cape Town",
                "description": "Matthew Rissik runs Renovo Studio from Cape Town, designing websites and doing SEO for South African businesses. Websites from R999, live in 1–3 days.",
                "h1": "Matthew Rissik, founder of Renovo Studio", "trail": [("Home", "/"), ("About", "/about")], "nav": "/about",
                "body": about, "keyword": "matthew rissik", "priority": "0.6", "page_type": "AboutPage"})

    # ------------------------------------------------------------------ contact
    wa = b.wa_link()
    wa_line = f'<p><a class="btn btn-wa" href="{esc(wa)}" target="_blank" rel="noopener">{b.ICON_WA}WhatsApp me</a></p>' if wa else ""
    contact = f'''<section class="hero"><div class="wrap split">
<div><p class="eyebrow">Get started</p>
<h1>Get your website started</h1>
<p class="lede">Tell me what your business does, where you work and how people should reach you. I’ll reply with the size that fits, the price and when it can go live. R999 for 3–5 pages, R1,799 for up to 10, built in 1–3 days.</p>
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
<label>Size<select name="size"><option>3–5 pages (R999)</option><option>Up to 10 pages (R1,799)</option><option>Bigger, I need a quote</option><option>Not sure yet</option></select></label>
<label>Your phone or email<input name="reply" required autocomplete="email"></label>
<button class="btn" type="submit">{esc(O.CTA)} <span aria-hidden="true">→</span></button>
<p class="small">This opens your email app with the message filled in. Nothing is stored on this website.</p>
</form>
</div></section>'''
    js = ("document.getElementById('start').addEventListener('submit',function(e){e.preventDefault();var f=e.target,v=function(n){return f.elements[n].value};"
          "var body='Name: '+v('name')+'\\nBusiness: '+v('business')+'\\nWhat we do and where: '+v('about')+'\\nSize: '+v('size')+'\\nReply to: '+v('reply');"
          f"location.href='mailto:{O.EMAIL}?subject='+encodeURIComponent('Website enquiry: '+(v('business')||v('name')))+'&body='+encodeURIComponent(body);}});")
    out.append({"path": "/contact", "file": "contact.html", "title": "Get Your Website Started | Renovo Studio",
                "description": "Get your website started with Renovo Studio: tell me what you do and where. R999 for 3–5 pages or R1,799 for up to 10, live in 1–3 days.",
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
<ul class="chips"><li><a href="/">Home</a></li><li><a href="/websites">Websites and prices</a></li><li><a href="/seo">SEO</a></li><li><a href="/work">Work</a></li><li><a href="/contact">Get started</a></li></ul>
</div></section>'''
    out.append({"path": "/404", "file": "404.html", "title": "Page Not Found | Renovo Studio", "description": "This page isn’t here. It may have moved when the site was rebuilt. Find Renovo Studio’s website prices, SEO, work and contact pages instead.",
                "h1": "That page isn’t here", "trail": [], "body": nf, "noindex": True})
    return out
