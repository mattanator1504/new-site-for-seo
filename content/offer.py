"""Every fact the site states lives here. Source: RENOVO-BRIEF.md (13 Dec 2026).

Rule: never invent a fact. Anything Matthew hasn't confirmed stays None and shows up
in blockers(), and the copy is written around it.
"""

SITE_URL = "https://renovostudio.co"
EMAIL = "matt@renovostudio.co"   # ⚠ mailbox being set up by Matthew
WHATSAPP = None                        # ⚠ digits only, e.g. "27821234567". When set, every CTA becomes one tap to WhatsApp.
SEO_PRICE_ZAR = 600                    # SEO from R600 a month (Matthew, 13 Dec 2026)
SEO_MIN_TERM = None                    # ⚠ minimum term for SEO, e.g. "3 months".
HOSTING = "R49 a month"                # Matthew, 13 Dec 2026: the price includes hosting; hosting is R49 a month
PRICE_INCLUDES = None                  # ⚠ domain? edits after launch? who owns it? Unanswered: no copy about those.
US_CHARTS_OK = False                   # ⚠ Extreme Makeover / JB Custom Design / Wayland numbers stay off until confirmed.

CTA = "Get your website started"

ORG_DESCRIPTION = ("Website design and SEO for South African small businesses. Websites from R999, "
                   "built in 1–3 days at a fixed price agreed before any work starts.")
OG_SUB = "Renovo Studio · websites from R999, live in 1–3 days"
ORG_SAME_AS: list[str] = []            # add Google Business Profile, Clutch, GoodFirms etc. as they go live
PERSON_SAME_AS = [
    "https://matthewrissik.com",
    "https://www.linkedin.com/in/matthew-rissik/",
    "https://x.com/matthewrissik",
    "https://www.youtube.com/@MatthewRissik",
    "https://www.instagram.com/matthewrissik",
]

PACKAGES = [
    {"name": "3–5 pages", "price": "R999", "amount": 999, "what": "Home, about, services and contact. Most small businesses start here.", "time": "Built in 1–3 days · hosting R49 a month"},
    {"name": "Up to 10 pages", "price": "R1,799", "amount": 1799, "what": "Room for a page per service, so each one can show up for its own search.", "time": "Built in 1–3 days · hosting R49 a month", "featured": True},
    {"name": "Bigger than 10 pages", "price": "Custom quote", "amount": None, "what": "Tell me what you need. You get a fixed price before anything starts.", "time": "Timeline agreed with the quote"},
]
TERMS = "Fixed price, agreed before any work starts. Hosting is R49 a month. The same prices wherever you are in South Africa."

STEPS = [
    ("Message me", "Tell me what your business does, where you work and how people should reach you."),
    ("I send a quote and a plan", "The pages you need, the price and when it goes live. Fixed before any work starts."),
    ("I build it in 1–3 days", "You don’t need to write anything. Send photos and a logo if you have them."),
    ("You check it, it goes live", "You look it over, I make the changes, and it goes live."),
]

SEO_STEPS = [
    ("Send me your website", "And tell me what you do, where you work and which searches you want to show up for."),
    ("I tell you what I’d fix first", "The pages, the fixes and the monthly price. Agreed before anything starts."),
    ("I do the work each month", "New pages, technical fixes and your Google Business Profile, in the order that matters most."),
    ("You get a report", "What I did, what went live and what Google Search Console shows. Every month."),
]

WEB_FACTS = ["From **R999**", "Live in **1–3 days**", "Fixed price, agreed first"]
SEO_FACTS = ["From **R600** a month", "Exact price agreed **before** anything starts", "A report every month"]

SILVER = {
    "name": "Silver Solutions Logistics",
    "what": "Logistics · South Africa · website redesign",
    "note": "A website redesign of mine. Google Search Console, 16 months from December 2024.",
    "stats": [("Clicks from Google", "2.11K"), ("Times shown on Google", "60.4K"), ("Average position", "7.2")],
    "limit": "Search Console numbers, not sales.",
    "img": "/assets/img/site/silver-solutions.webp",
    "alt": "Silver Solutions Logistics website home page with a row of white trucks, on a lilac background",
}

WORK = [
    {"name": "Cape Town Dentist", "what": "Emergency dental practice · Cape Town",
     "note": "Headed “Emergency Dentist in Cape Town”, with the phone number and a booking form in the first screen.",
     "img": "/assets/img/site/cape-town-dentist.webp", "alt": "Cape Town Dentist website home page, headed “Emergency Dentist in Cape Town”, on a green background"},
    {"name": "Browns Picture Hanging", "what": "Artwork installation · Cape Town",
     "note": "Picture hanging and artwork installation in Cape Town, with a quote request button and WhatsApp a tap away.",
     "img": "/assets/img/site/browns-picture-hanging.webp", "url": "https://www.brownspicturehanging.co.za/",
     "alt": "Browns Picture Hanging website home page, headed “Art deserves the perfect place”, on a charcoal background"},
]

FOOTER_WEB = [
    ("website-design-cape-town", "Website design Cape Town"),
    ("web-design-pretoria", "Web design Pretoria"),
    ("web-design-sandton", "Web design Sandton"),
    ("website-design-durban", "Website design Durban"),
    ("wordpress-website-design-south-africa", "Do you need WordPress?"),
]
FOOTER_SEO = [
    ("seo-south-africa", "SEO South Africa"),
    ("seo-cape-town", "SEO Cape Town"),
    ("seo-johannesburg", "SEO Johannesburg"),
    ("seo-durban", "SEO Durban"),
]


def blockers() -> list[str]:
    out = []
    if not WHATSAPP:
        out.append("WhatsApp number (content/offer.py WHATSAPP). CTAs point to /contact and email until it's set.")
    out.append("Email matt@renovostudio.co must be receiving mail before launch.")
    if not PRICE_INCLUDES:
        out.append("What the website price includes besides hosting (domain, edits after launch, ownership). No copy about those yet.")
    out.append("Hosting: pages say 'Hosting is R49 a month'. Confirm that's monthly and separate from the build price.")
    if not SEO_PRICE_ZAR:
        out.append("SEO monthly price. SEO pages say the price comes before anything starts.")
    if not SEO_MIN_TERM:
        out.append("SEO minimum term. Not mentioned on SEO pages yet.")
    if not US_CHARTS_OK:
        out.append("US Search Console charts (Extreme Makeover, JB Custom Design, Wayland). Not shown.")
    out.append("Matthew adds 301s on matthewrissik.com only after each page here is live.")
    return out
