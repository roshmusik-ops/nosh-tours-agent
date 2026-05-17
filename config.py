"""Configuration for Nosh Tours Lead Agent (premium B2B outreach)."""

BRAND = {
    "company": "Nosh Tours LLP",
    "founder": "Nosh Tours Team",
    "phone": "+91 95676 32255",  # WhatsApp
    "call_phone": "+91 94296 90949",
    "email": "nosh.stays@gmail.com",
    "website": "https://www.noshtours.com",
    "tagline": "Creating journeys with savouries.",
    "positioning": "Official travel partner of Roshmusik Official",
    "offices": ["Mannuthy, Thrissur (Kerala) 680651", "Maval, Pune (Maharashtra) 410405"],
    "past_work": [
        "curated honeymoon journeys to the Maldives",
        "corporate retreats to Bali & Thailand",
        "destination weddings in Dubai",
    ],
    "destinations": [
        # Asia
        "Thailand", "Bali", "Malaysia", "Singapore", "Vietnam", "Cambodia",
        "Hong Kong", "Macau",
        # Islands
        "Maldives", "Sri Lanka", "Lakshadweep",
        # Middle East & beyond
        "Dubai", "Turkey", "Kenya", "Azerbaijan", "Georgia", "Russia", "Europe",
    ],
    "services": [
        "Curated international tour packages",
        "Luxury honeymoon journeys",
        "Corporate retreats & MICE travel",
        "Destination weddings",
        "Cruises (Singapore, Dubai, Lakshadweep)",
        "Fixed & individual departures with flights, visas, stays, meals & insurance",
    ],
    # Optional. Replace with your real Calendly / booking link if available.
    "booking_link": "",
}

# Autonomous agent settings (Level B: auto-send routine replies, draft complex ones).
AGENT = {
    # Hard daily caps so we never get Gmail-flagged.
    "max_pitches_per_day": 40,           # initial cold emails
    "max_auto_replies_per_day": 80,      # automated responses to inbound
    "seconds_between_sends": 12,         # human-like cadence
    # Inbound classifications that we auto-send. Anything else becomes a DRAFT for your review.
    "auto_send_intents": [
        "interested",
        "wants_info",
        "wants_price",
        "not_interested",
        "unsubscribe",
        "out_of_office",
    ],
    # These intents always go to drafts so you can hand-craft the reply.
    "always_draft_intents": [
        "complex",
        "complaint",
        "angry",
        "legal",
    ],
}

# GIANT-TIER & PREMIUM B2B lead categories — large corporates, pharma majors,
# manufacturing giants, banks, HNI partners — clientele who book corporate
# retreats, MICE travel, incentive trips, destination weddings and luxury travel.
CATEGORIES = [
    # Pharma & life sciences (HQs / R&D centres / large plants)
    "pharmaceutical company",
    "pharma manufacturing company",
    "biotech company",
    "medical devices company",
    "clinical research organisation",
    # IT / tech giants & SaaS
    "it company",
    "software company",
    "it services company",
    "saas company",
    "technology park",
    "global capability centre",
    # Banking, finance & wealth
    "corporate bank office",
    "private bank",
    "investment bank",
    "asset management company",
    "wealth management firm",
    "stock broking firm",
    "chartered accountant firm",
    "insurance company office",
    # Manufacturing giants
    "automobile manufacturer",
    "auto component manufacturer",
    "engineering manufacturing company",
    "chemical manufacturing company",
    "steel manufacturing company",
    "cement company",
    "electronics manufacturing",
    # FMCG & consumer
    "fmcg company",
    "consumer goods company",
    "food processing company",
    "beverage company",
    # Energy & infrastructure
    "oil and gas company",
    "power company",
    "renewable energy company",
    "infrastructure company",
    "construction company headquarters",
    # Large corporate offices / MNCs / GCCs
    "corporate headquarters",
    "multinational company office",
    "business park",
    "sez corporate park",
    # Premium hospitality (referral partners)
    "5 star hotel",
    "luxury resort",
    "boutique hotel",
    "premium banquet hall",
    # Premium wedding & lifestyle
    "destination wedding planner",
    "luxury wedding planner",
    "high end bridal lounge",
    "premium jewellery showroom",
    "luxury car showroom",
    "luxury watch showroom",
    # Healthcare leadership (large hospital groups)
    "corporate hospital",
    "multi specialty hospital",
    "super specialty hospital",
    "ivf clinic",
    "cosmetic surgery clinic",
    "diagnostic chain headquarters",
    # Professional services
    "law firm",
    "architecture firm",
    "management consulting firm",
    "advertising agency",
    # Premium education
    "international school",
    "ib school",
    "engineering college",
    "medical college",
    "business school",
    # Premium retail
    "luxury showroom",
    "designer boutique",
    "premium textile showroom",
    # Real estate
    "luxury villa builder",
    "premium real estate developer",
    # Clubs & associations
    "country club",
    "gymkhana club",
    "rotary club",
    "lions club",
    "chamber of commerce",
    "industry association",
]


KERALA_CITIES = [
    "Thiruvananthapuram",
    "Kollam",
    "Pathanamthitta",
    "Alappuzha",
    "Kottayam",
    "Idukki",
    "Ernakulam",
    "Thrissur",
    "Palakkad",
    "Malappuram",
    "Kozhikode",
    "Wayanad",
    "Kannur",
    "Kasaragod",
]

TAMILNADU_CITIES = [
    "Chennai",
    "Coimbatore",
    "Madurai",
    "Tiruchirappalli",
    "Salem",
    "Tirunelveli",
    "Tiruppur",
    "Vellore",
    "Erode",
    "Thoothukudi",
    "Dindigul",
    "Thanjavur",
    "Ranipet",
    "Sivaganga",
    "Karur",
    "Namakkal",
    "Kanchipuram",
    "Tiruvannamalai",
    "Pudukkottai",
    "Nagapattinam",
    "Cuddalore",
    "Villupuram",
    "Krishnagiri",
    "Dharmapuri",
    "Theni",
    "Virudhunagar",
    "Ramanathapuram",
    "Kanyakumari",
    "Nilgiris",
    "Ariyalur",
    "Perambalur",
    "Tenkasi",
    "Chengalpattu",
    "Tirupathur",
    "Mayiladuthurai",
    "Kallakurichi",
    "Tiruvallur",
    "Tiruvarur",
]

# All-India premium markets: every state's HNI / corporate hub where
# luxury travel, MICE, destination weddings and pharma/banking HQs concentrate.
PREMIUM_INDIA_CITIES = [
    # National Capital Region
    "New Delhi", "Gurugram", "Noida", "Greater Noida", "Faridabad", "Ghaziabad",
    # Maharashtra
    "Mumbai", "Navi Mumbai", "Thane", "Pune", "Nagpur", "Nashik", "Aurangabad",
    "Lonavala", "Kolhapur",
    # Karnataka
    "Bengaluru", "Mysuru", "Mangaluru", "Hubballi", "Belagavi",
    # Telangana & Andhra Pradesh
    "Hyderabad", "Secunderabad", "Visakhapatnam", "Vijayawada", "Amaravati",
    "Tirupati", "Guntur",
    # Tamil Nadu (premium hubs)
    "Chennai", "Coimbatore", "Madurai", "Tiruchirappalli", "Salem", "Tiruppur",
    # Kerala (premium hubs)
    "Kochi", "Thiruvananthapuram", "Kozhikode", "Thrissur", "Kannur",
    # West Bengal
    "Kolkata", "Howrah", "Siliguri", "Durgapur",
    # Gujarat
    "Ahmedabad", "Surat", "Vadodara", "Rajkot", "Gandhinagar", "Jamnagar",
    # Rajasthan (luxury weddings hub)
    "Jaipur", "Udaipur", "Jodhpur", "Kota", "Ajmer",
    # Madhya Pradesh
    "Indore", "Bhopal", "Jabalpur", "Gwalior",
    # Uttar Pradesh
    "Lucknow", "Kanpur", "Varanasi", "Agra", "Meerut", "Prayagraj",
    # Punjab & Haryana & Chandigarh
    "Chandigarh", "Mohali", "Panchkula", "Ludhiana", "Amritsar", "Jalandhar",
    # Bihar & Jharkhand
    "Patna", "Ranchi", "Jamshedpur", "Dhanbad",
    # Odisha
    "Bhubaneswar", "Cuttack", "Rourkela",
    # Chhattisgarh
    "Raipur", "Bilaspur",
    # Assam & North-East
    "Guwahati", "Shillong", "Imphal", "Agartala",
    # Uttarakhand & Himachal
    "Dehradun", "Haridwar", "Shimla",
    # Jammu & Kashmir
    "Srinagar", "Jammu",
    # Goa
    "Panaji", "Margao",
    # Union Territories
    "Puducherry",
]

# Backwards-compatible alias used by scrapers / scheduled jobs.
ALL_CITIES = PREMIUM_INDIA_CITIES
