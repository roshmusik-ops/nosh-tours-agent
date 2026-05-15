# Nosh Tours — Premium Lead Agent

Automated B2B lead-generation agent that finds **premium** prospects (corporate offices, 5-star hotels, destination wedding planners, multi-specialty hospitals, top professional firms, premium showrooms, international schools, etc.), generates personalised travel pitches, and reaches out via email and WhatsApp.

Positioning: **Official travel partner of Roshmusik Official.**

## Features
- 🔍 Scrapes Google Maps for premium businesses by category + city (no paid API)
- 🧠 Uses Gemini to write premium-tone cold emails (no discounts, concierge voice)
- 💬 WhatsApp click-to-chat with a personalised, professional opener
- 📊 Streamlit dashboard to review leads, approve pitches, and send
- ✉️ Sends emails via Gmail SMTP (with your approval)

## Setup

### 1. Python 3.10+
https://www.python.org/downloads/

### 2. Install dependencies
```powershell
pip install -r requirements.txt
playwright install chromium
```

### 3. Configure secrets
Copy `.env.example` to `.env` and fill in:
- `GEMINI_API_KEY` — from https://aistudio.google.com/apikey
- `GMAIL_USER` — the Gmail you'll send from (e.g. info@noshtours.com)
- `GMAIL_APP_PASSWORD` — 16-char app password from https://myaccount.google.com/apppasswords

### 4. Scrape premium leads
```powershell
python scraper.py --category "5 star hotel" --city "Kochi" --limit 25
python scraper.py --category "corporate office" --city "Pune" --limit 25
```

### 5. Generate premium pitches
```powershell
python pitcher.py
```

### 6. Review + send via dashboard
```powershell
streamlit run dashboard.py
```

## Project structure
```
nosh-tours-agent/
├── .env                 # secrets (NOT committed)
├── .env.example
├── requirements.txt
├── config.py            # brand info + premium categories + cities
├── scraper.py           # Google Maps scraper
├── pitcher.py           # Gemini pitch generator (premium tone)
├── outreach.py          # Gmail sender
├── dashboard.py         # Streamlit UI
└── data/
    └── leads.csv        # output
```

## Target audience
**Premium customers only.** Categories include corporate offices, IT companies,
5-star hotels, luxury resorts, destination wedding planners, premium jewellery
& bridal lounges, multi-specialty hospitals, IVF clinics, chartered accountant
firms, law firms, wealth advisors, international schools, luxury showrooms,
villa builders, and clubs (Rotary, Lions, country clubs).

## Brand
- **Nosh Tours LLP** — *Creating journeys with savouries.*
- 💬 WhatsApp: +91 95676 32255 · 📞 Call: +91 94296 90949
- ✉️ info@noshtours.com · 🌐 noshtours.com
- 📍 Mannuthy, Thrissur (Kerala) · Maval, Pune (Maharashtra)
- ✈️ Destinations: Thailand, Bali, Malaysia, Singapore, Vietnam, Cambodia, Maldives, Sri Lanka, Lakshadweep, Dubai, Turkey, Kenya, Europe & more
