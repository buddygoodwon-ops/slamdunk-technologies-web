import json, io, re, os

BASE = os.path.dirname(os.path.abspath(__file__))
tpl = io.open(os.path.join(BASE, "page-template.html"), encoding="utf-8-sig").read()

FAQS = [
    ("What does SlamDunk Technologies actually do?",
     "We build and run agentic AI teams for small and medium businesses. A BuddyFetch.AI agent plans a job, uses real software tools to execute it, and reports the result back to you by phone, text, or email. Typical work includes lead prospecting, follow-up, marketing content, document handling, and internal workflow automation."),
    ("What is an MCP server and why would my website need one?",
     "An MCP server exposes your website's capabilities to AI assistants in a way they can call directly. Instead of an AI reading your page and telling a customer to call you, the assistant can check availability, get a quote, or book the appointment itself. SlamDunk converts your existing site rather than rebuilding it."),
    ("Do I have to replace my current website or software?",
     "No. We work with what you already have. Our agents use new or existing apps, and the MCP conversion layer sits in front of your current site rather than replacing it."),
    ("How do I manage the AI team?",
     "By phone, text, or email, the same way you would manage a person. You can ask an agent what it did today, give it a new task, or correct its approach. There is no new dashboard to learn."),
    ("How long does it take to get started?",
     "The first agent is scoped on a 30-minute demo call. After scope and access are agreed, the first workflows are configured and reviewed with you before anything goes live to customers. Exact timing depends on which systems the agent has to touch."),
    ("What does it cost?",
     "Pricing depends on how many agents and workflows you need and which systems they must reach. We quote after the demo so the number matches the actual scope instead of a generic package. Book the 30-minute demo for a specific quote."),
    ("Are the agents safe with my customer data?",
     "Access is scoped to what a workflow needs, and actions are logged so you can see what an agent did and when. Sensitive steps, such as payments, contracts, or records that identify a customer, are set up to require your approval before they run. Our Privacy Policy covers data handling in detail."),
    ("Will this replace my staff?",
     "No. It removes the repetitive work your team should not be doing, such as list building, follow-up, data entry, and status updates, so the people you already have can spend their time on customers and closing."),
    ("Do you only work with San Diego companies?",
     "We are based in San Diego and work with clients across the United States. Some of our own brands are San Diego focused, which is why local examples appear on this site."),
    ("How do I start?",
     "Book a 30-minute demo at calendly.com/glenn-wilbor-birdrockfunding/30min, or call or text 619-642-2087 and ask for Buddy, or email buddy@buddyfetch.ai."),
]

features = []
for q, a in FAQS:
    features.append(
        '          <div class="feature">\n'
        '            <div>\n'
        '              <h3><a href="faq.html">%s</a></h3>\n'
        '              <p>%s</p>\n'
        '            </div>\n'
        '          </div>' % (q, a)
    )
features = "\n".join(features)

faq_ld = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "@id": "https://slamdunktechnologies.com/faq#faqpage",
    "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS
    ],
}

local_ld = {
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "@id": "https://slamdunktechnologies.com/#localbusiness",
    "name": "SlamDunk Technologies",
    "alternateName": "SlamDunk",
    "url": "https://slamdunktechnologies.com",
    "image": "https://slamdunktechnologies.com/assets/hero.jpg",
    "logo": "https://slamdunktechnologies.com/assets/dogicon.jpg",
    "telephone": "+1-619-642-2585",
    "email": "buddy@buddyfetch.ai",
    "priceRange": "$$",
    "description": "SlamDunk Technologies builds and manages agentic AI teams for small and medium businesses: AI agents, MCP server conversion of existing websites, web design, and AI-powered marketing.",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "5234 Cushman Place #300",
        "addressLocality": "San Diego",
        "addressRegion": "CA",
        "postalCode": "92110",
        "addressCountry": "US",
    },
    "areaServed": [
        {"@type": "City", "name": "San Diego"},
        {"@type": "AdministrativeArea", "name": "San Diego County"},
        {"@type": "State", "name": "California"},
        {"@type": "Country", "name": "United States"},
    ],
    "founder": {"@type": "Person", "name": "Glenn Wilbor", "jobTitle": "Founder & CEO"},
    "parentOrganization": {"@type": "Organization", "name": "BuddyFetch.AI", "url": "https://www.buddyfetch.ai"},
    "contactPoint": [{
        "@type": "ContactPoint",
        "contactType": "customer service",
        "name": "Buddy Goodwon",
        "telephone": "+1-619-642-2585",
        "email": "buddy@buddyfetch.ai",
        "areaServed": "US",
        "availableLanguage": "English",
    }],
    "knowsAbout": [
        "agentic AI", "AI agents", "MCP server conversion", "AI SEO",
        "web design", "AI marketing automation", "workflow automation",
    ],
    "sameAs": ["https://www.buddyfetch.ai/slamdunk"],
    "hasOfferCatalog": {
        "@type": "OfferCatalog",
        "name": "SlamDunk Technologies services",
        "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Agentic AI team deployment", "serviceType": "AI agents"}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "MCP server conversion of website", "serviceType": "MCP server"}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Web design", "serviceType": "Web design"}},
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "AI marketing", "serviceType": "Marketing automation"}},
        ],
    },
}

out = tpl
out = out.replace("{{TITLE}}", "Frequently Asked Questions")
out = out.replace("{{DESCRIPTION}}", "Answers to common questions about SlamDunk Technologies: agentic AI teams, MCP server conversion of websites, pricing, data safety, onboarding and how to get started.")
out = out.replace("{{BACK_HREF}}", "index.html")
out = out.replace("{{BACK_LABEL}}", "Back to home")
out = out.replace("{{HEADING_CLASS}}", "")
out = out.replace("{{HEADING}}", 'SlamDunk Technologies <span class="page-accent">FAQ</span>')
out = out.replace("{{LEAD}}", "Straight answers about agentic AI teams, MCP server conversion, cost, and how a SlamDunk engagement actually runs. If your question is not here, call or text 619-642-2087 and ask for Buddy.")
out = out.replace("{{LIST_LABEL}}", "QUESTIONS AND ANSWERS")
out = out.replace("{{FEATURES}}", features)
out = out.replace("{{MAIN_MENU_BLOCK}}", "")
out = out.replace("{{CTA_HREF}}", "https://calendly.com/glenn-wilbor-birdrockfunding/30min")
out = out.replace("{{CTA_TEXT}}", "Book a 30-min Demo")

# add canonical + schema blocks before </head>
extra = []
extra.append('  <link rel="canonical" href="https://slamdunktechnologies.com/faq">')
extra.append('<script type="application/ld+json">\n' + json.dumps(faq_ld, indent=2, ensure_ascii=False) + '\n</script>')
extra.append('<script type="application/ld+json">\n' + json.dumps(local_ld, indent=2, ensure_ascii=False) + '\n</script>')
out = out.replace("</head>", "\n".join(extra) + "\n</head>", 1)

with io.open(os.path.join(BASE, "faq.html"), "w", encoding="utf-8", newline="\n") as f:
    f.write(out)

print("faq.html written, bytes:", len(out.encode("utf-8")))
print("placeholders left:", re.findall(r"\{\{[A-Z_]+\}\}", out))
