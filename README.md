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

## Autonomous Agent (Level B)

Run the full pipeline hands-free:

```powershell
python agent.py             # full daily run: pitch -> auto-approve -> send -> auto-reply
python agent.py --dry-run   # safe test, classifies & shows actions but sends nothing
python agent.py --replies-only   # only process inbox replies
```

What it does each run:

1. **Generates premium pitches** for new leads (Gemini, capped at `2x max_pitches_per_day`).
2. **Auto-approves** up to `max_pitches_per_day` (default 40) — skipping `do_not_contact.csv`.
3. **Sends** approved emails via Gmail SMTP, 3-12 sec rate-limited.
4. **Reads inbox** (last 7 days, unread only) and **classifies each reply**:
   - `interested`, `wants_info`, `wants_price`, `not_interested`, `unsubscribe`, `out_of_office` → **auto-sent**
   - `complex`, `complaint`, `angry`, `legal` → saved as **Gmail Draft** for you
5. **Honours unsubscribes** automatically (added to `data/do_not_contact.csv`, never contacted again).
6. **Logs every action** to `data/agent_log.csv`.

Daily caps live in `config.py` under `AGENT` — tune `max_pitches_per_day`, `max_auto_replies_per_day`, etc.

### Scheduled execution

`@.github/workflows/agent-daily.yml` runs the agent every weekday at **09:00 IST** via GitHub Actions.
Add these repo secrets in Settings → Secrets → Actions:
- `GEMINI_API_KEY`
- `GMAIL_USER`
- `GMAIL_APP_PASSWORD`

Trigger a manual run from the **Actions** tab → *Nosh Tours Agent (daily)* → *Run workflow*.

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
