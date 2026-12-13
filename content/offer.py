"""Every fact the site states lives here. Source: RENOVO-BRIEF.md (13 Dec 2026).

Rule: never invent a fact. Anything Matthew hasn't confirmed stays None and shows up
in blockers(), and the copy is written around it.
"""

SITE_URL = "https://renovostudio.co"
EMAIL = "matt@renovostudio.co"   # ⚠ mailbox being set up by Matthew
WHATSAPP = None                        # ⚠ digits only, e.g. "27821234567". When set, every CTA becomes one tap to WhatsApp.
SEO_PRICE_ZAR = 600                    # SEO from R600 a month (Matthew, 13 Dec 2026)
SEO_MIN_TERM = None                    # ⚠ minimum term for SEO, e.g. "3 months".
HOSTING = "Free while your site is with me"   # Matthew, 13 Dec 2026: hosting is free for as long as the client stays with Renovo
PRICE_INCLUDES = None                  # ⚠ domain? edits after launch? who owns it? Unanswered: no copy about those.
US_CHARTS_OK = False                   # ⚠ Extreme Makeover / JB Custom Design / Wayland numbers stay off until confirmed.

CTA = "Get your website started"

ORG_DESCRIPTION = ("Website design and SEO for small businesses, run by Matthew Rissik from Cape Town for clients in "
                   "South Africa and abroad. Websites built in 1–3 days at a fixed price agreed before any work starts.")
OG_SUB = "Renovo Studio · websites and SEO, from Cape Town"
OG_SUB_ZA = "Renovo Studio · websites from R999, live in 1–3 days"   # SA landing pages
ORG_SAME_AS: list[str] = []            # add Google Business Profile, Clutch, GoodFirms etc. as they go live
PERSON_SAME_AS = [
    "https://matthewrissik.com",
    "https://www.linkedin.com/in/matthew-rissik/",
    "https://x.com/matthewrissik",
    "https://www.youtube.com/@MatthewRissik",
    "https://www.instagram.com/matthewrissik",
]

PACKAGES = [
    {"name": "3–5 pages", "price": "R999", "amount": 999, "what": "Home, about, services and contact. Most small businesses start here.", "time": "Built in 1–3 days · free hosting"},
    {"name": "Up to 10 pages", "price": "R1,799", "amount": 1799, "what": "Room for a page per service, so each one can show up for its own search.", "time": "Built in 1–3 days · free hosting", "featured": True},
    {"name": "Bigger than 10 pages", "price": "Custom quote", "amount": None, "what": "Tell me what you need. You get a fixed price before anything starts.", "time": "Timeline agreed with the quote"},
]
TERMS = "Fixed price, agreed before any work starts. Hosting is free for as long as your site is with me. The same prices wherever you are in South Africa."

STEPS = [
    ("We talk, and you get a price", "A WhatsApp, a call or an email about what you do, where you work and what you want people to do on the site. You get a fixed price and a date before anything starts."),
    ("I design it and write every word", "Send photos and your logo if you have them. I build the pages and write the words, with a way to call or message you on every page."),
    ("You check it, and it goes live", "You look it over on your phone and tell me what to change. Once you’re happy, it goes live on free hosting."),
]
STEP_TILES = [("Day", "1"), ("Day", "2"), ("Day", "3")]
STEP_AFTER = "After that, if you want more people finding you on Google, that’s what [SEO](/seo) is for."

SEO_STEPS = [
    ("I look at where you stand", "Which searches you show up for now, what’s holding the site back and which pages are missing. Then a plan and a monthly price, agreed before anything starts."),
    ("Fixes first", "Slow pages, missing titles and anything that stops Google reading the site properly."),
    ("New pages and profile updates", "A page for each service and area you want to be found for, and regular updates to your Google Business Profile."),
    ("A short report", "What I did that month, which pages went live and what Google Search Console is showing."),
]
SEO_STEP_TILES = [("Week", "1"), ("Month", "1"), ("Each", "month"), ("Month", "end")]

WEB_FACTS = ["From **R999**", "Live in **1–3 days**", "**Free hosting** while you’re with me"]
# Facts for the core pages, which are read by businesses anywhere: no prices.
INTL_WEB_FACTS = ["Live in **1–3 days**", "A fixed price **before** we start", "**Free hosting** while you’re with me"]
INTL_SEO_FACTS = ["Monthly price agreed **upfront**", "New pages and fixes every month", "A clear report each month"]
SEO_FACTS = ["From **R600** a month", "Exact price agreed **before** anything starts", "A report every month"]

SILVER = {
    "name": "Silver Solutions Logistics",
    "what": "Logistics · South Africa · website redesign",
    "note": "Website redesign with SEO built in. Google Search Console, 16 months from December 2024.",
    "stats": [("Clicks from Google", "2.11K"), ("Times shown on Google", "60.4K"), ("Average position", "7.2")],
    "limit": "Source: Google Search Console.",
    "img": "/assets/img/work/silver-solutions-card.webp",
    "alt": "Silver Solutions logo",
}

# Projects as listed on matthewrissik.com/projects (Matthew's own site). "preview" = a screenshot of the live
# site's first screen; everything else shows the logo tile. Silver Solutions is never linked (domain hijacked).
PROJECTS = [
    {"slug": "browns-picture-hanging", "video": True, "name": "Browns Picture Hanging", "sector": "Artwork installation", "preview": True,
     "note": "Website for a Cape Town picture hanging and artwork installation service.", "url": "https://www.brownspicturehanging.co.za/"},
    {"slug": "mahn-group", "video": True, "name": "The M.A.H.N Group", "sector": "Construction", "preview": True,
     "note": "Website for a San Antonio builder of custom homes, rentals and commercial projects.", "url": "https://www.mahnconstruction.com/"},
    {"slug": "jb-custom-design", "video": True, "name": "JB Custom Design", "sector": "Cabinetry and interiors", "preview": True,
     "note": "Website for a Las Vegas custom cabinetry and interior design studio.", "url": "https://www.jbcustomdesign.com/"},
    {"slug": "extreme-makeover", "video": True, "name": "Extreme Makeover", "sector": "Home repair", "preview": True,
     "note": "Website for a Pelham, NH contractor doing remodels, repairs and decks.", "url": "https://www.extrememakeovercustomhomerepair.com/"},
    {"slug": "cape-town-dentist", "name": "Cape Town Dentist", "sector": "Dental",
     "note": "Website for an emergency dental practice in Cape Town."},
    {"slug": "silver-solutions", "name": "Silver Solutions Logistics", "sector": "Logistics",
     "note": "A logistics website redesign that leads with the company’s main services, with a simple quote request."},
    {"slug": "karpel-associates", "video": True, "name": "Karpel Associates", "sector": "Executive search",
     "note": "Website for an executive search firm that recruits for renewable energy.", "url": "https://karpelassociates.com/"},
    {"slug": "a-better-quality-roofing", "video": True, "name": "A Better Quality Roofing", "sector": "Roofing",
     "note": "Website for a roofing company serving the St. Louis metro area and Illinois.", "url": "https://www.abetterqualityroofingllc.com/"},
    {"slug": "wayland-kitchens", "video": True, "name": "Wayland Kitchens & Baths", "sector": "Kitchens and baths",
     "note": "Website for a kitchen and bath remodelling company in Needham, Massachusetts.", "url": "https://waylandkitchens.com/"},
    {"slug": "lloyds-global-logistics", "name": "Lloyd’s Global Logistics", "sector": "Logistics", "kind": "Website and SEO",
     "note": "Website and SEO for a logistics company."},
    {"slug": "ramjee-aesthetics", "name": "Ramjee Aesthetics", "sector": "Medical aesthetics",
     "note": "Website for a medical aesthetics clinic, with online booking."},
    {"slug": "mike-k-realtor", "video": True, "name": "Mike K Realtor", "sector": "Real estate",
     "note": "A brand website for a new real estate agent."},
    {"slug": "fractional-ceo", "video": True, "name": "Fractional CEO", "sector": "Consulting", "kind": "Website and SEO",
     "note": "A launch website and SEO plan for a new fractional executive firm."},
]
LOCAL_TILES = ["browns-picture-hanging", "cape-town-dentist"]   # shown on South African pages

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
    if not SEO_PRICE_ZAR:
        out.append("SEO monthly price. SEO pages say the price comes before anything starts.")
    if not SEO_MIN_TERM:
        out.append("SEO minimum term. Not mentioned on SEO pages yet.")
    if not US_CHARTS_OK:
        out.append("US Search Console charts (Extreme Makeover, JB Custom Design, Wayland). Not shown.")
    out.append("Matthew adds 301s on matthewrissik.com only after each page here is live.")
    return out
