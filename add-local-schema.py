import json, io, os
BASE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(BASE, "structured-data.json")
data = json.load(io.open(p, encoding="utf-8-sig"))
ids = [n.get("@id") for n in data]
if "https://slamdunktechnologies.com/#localbusiness" not in ids:
    data.append({
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "@id": "https://slamdunktechnologies.com/#localbusiness",
        "name": "SlamDunk Technologies",
        "url": "https://slamdunktechnologies.com",
        "telephone": "+1-619-642-2585",
        "email": "buddy@buddyfetch.ai",
        "priceRange": "$$",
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
        "parentOrganization": {"@id": "https://slamdunktechnologies.com/#organization"},
        "knowsAbout": ["agentic AI", "AI agents", "MCP server conversion", "AI SEO", "web design", "AI marketing automation"],
    })
    with io.open(p, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print("structured-data.json updated; nodes:", len(data))
else:
    print("already present; nodes:", len(data))
