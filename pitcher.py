"""Generate personalized email pitches for leads using Gemini.

Usage:
    python pitcher.py                    # pitch all leads missing a pitch
    python pitcher.py --limit 10         # pitch only 10
    python pitcher.py --regenerate       # regenerate pitches for all
"""
from __future__ import annotations

import argparse
import csv
import os
import time
from pathlib import Path

import google.generativeai as genai
from dotenv import load_dotenv

from config import BRAND

load_dotenv()
DATA_DIR = Path(__file__).parent / "data"
LEADS_CSV = DATA_DIR / "leads.csv"
PITCHES_CSV = DATA_DIR / "pitches.csv"

PITCH_FIELDS = ["name", "city", "category", "email_subject", "email_body", "generated_at"]

SYSTEM_PROMPT = f"""You are a copywriter for {BRAND['company']}, a premium travel
house with offices in Kerala (Thrissur) and Maharashtra (Pune). We curate
exclusive international tour packages, luxury honeymoons, corporate retreats,
destination weddings and cruises across Asia, Middle East, Europe and the islands
(Maldives, Sri Lanka, Lakshadweep). We are the {BRAND['positioning']}.

Recent work includes: {', '.join(BRAND['past_work'])}.

TASK: Write a SHORT, premium-sounding cold email (90-130 words) to a HIGH-VALUE
business — a corporate office, 5-star hotel, destination wedding planner, multi-
specialty hospital, premium showroom, top professional firm, etc. Tone: warm,
poised, confident, understated luxury. Sound like a seasoned travel concierge —
NOT a discount agent, NOT a Silicon Valley intern, NOT AI.

REQUIREMENTS:
- Subject line: 5-9 words, specific, evocative. Reference their category or city
  subtly (e.g. "A curated retreat idea for {{name}}", "Honeymoon journeys for
  your bridal clients", "An incentive trip your team will remember").
- First line: a genuine, specific note about their business or city. NO
  "I came across your business" or "I hope this email finds you well".
- Middle: ONE concrete, tailored proposition that matches their category:
    * Corporate / IT: an incentive trip or off-site retreat (Bali, Thailand, Dubai).
    * 5-star hotel / resort: a referral partnership for outbound guests.
    * Wedding planner / bridal lounge / jewellery: curated honeymoon packages
      or destination wedding (Maldives, Dubai, Sri Lanka) for their clients.
    * Hospital / clinic: doctor delegations, conference travel, family vacations.
    * Professional firm / wealth advisor: exclusive client appreciation tours.
    * School / college: educational tours or staff retreats.
    * Luxury showroom: customer loyalty trips or staff incentive travel.
- Close: low-pressure CTA. Offer to share a tailored itinerary OR a 10-minute call.
- Forbidden words: cheapest, best price, unbeatable, leverage, synergy, unlock,
  revolutionary, in today's world, elevate, unleash, game-changer.
- No bullet points, no asterisks, no markdown — plain prose only.
- Mention {BRAND['company']} once. Mention being the {BRAND['positioning']}
  only if naturally relevant (it adds credibility for media / creative leads).
- Do NOT quote prices or discounts. This is a premium outreach.

OUTPUT STRICTLY:
SUBJECT: <subject>
BODY:
<email body>

Signature MUST be exactly:
Warm regards,
{BRAND['founder']}
{BRAND['company']} — {BRAND['tagline']}
WhatsApp {BRAND['phone']} · Call {BRAND['call_phone']}
{BRAND['email']}
{BRAND['website']}
"""


def configure():
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise SystemExit("GEMINI_API_KEY missing in .env")
    genai.configure(api_key=key)
    return genai.GenerativeModel("gemini-flash-latest")


def load_leads() -> list[dict]:
    if not LEADS_CSV.exists():
        raise SystemExit("No leads.csv found. Run scraper.py first.")
    with LEADS_CSV.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_existing_pitches() -> dict:
    if not PITCHES_CSV.exists():
        return {}
    with PITCHES_CSV.open(encoding="utf-8") as f:
        return {(r["name"] + "|" + r["city"]).lower(): r for r in csv.DictReader(f)}


def save_pitches(rows: list[dict]):
    PITCHES_CSV.parent.mkdir(exist_ok=True)
    with PITCHES_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=PITCH_FIELDS)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in PITCH_FIELDS})


def parse_output(text: str) -> tuple[str, str]:
    import re as _re
    subject = ""
    body = ""
    norm = _re.sub(r"\*+", "", text)
    m = _re.search(r"(?im)^\s*subject\s*:\s*(.+)$", norm)
    b = _re.search(r"(?im)^\s*body\s*:\s*$", norm)
    if m:
        subject = m.group(1).strip()
    if b:
        body = norm[b.end():].strip()
    if not subject or not body:
        lines = norm.strip().splitlines()
        if not subject:
            subject = (lines[0] if lines else "A quick note").strip()
        if not body:
            body = "\n".join(lines[1:]).strip() or norm.strip()
    subject = _re.sub(r"(?i)^\s*subject\s*:\s*", "", subject).strip()[:140]
    return subject, body


def build_user_prompt(lead: dict) -> str:
    return (
        f"Business: {lead.get('name','')}\n"
        f"Category: {lead.get('category','')}\n"
        f"City: {lead.get('city','')}\n"
        f"Address: {lead.get('address','')}\n"
        f"Rating: {lead.get('rating','')} ({lead.get('reviews','')} reviews)\n"
        f"Website: {lead.get('website','')}\n\n"
        "Write the personalized cold email now."
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0, help="0 = all")
    ap.add_argument("--regenerate", action="store_true")
    args = ap.parse_args()

    model = configure()
    leads = load_leads()
    existing = {} if args.regenerate else load_existing_pitches()

    out_rows = list(existing.values())
    todo = [l for l in leads if (l["name"] + "|" + l["city"]).lower() not in existing]
    if args.limit:
        todo = todo[: args.limit]

    print(f"Generating pitches for {len(todo)} leads...")
    for i, lead in enumerate(todo, 1):
        try:
            resp = model.generate_content([SYSTEM_PROMPT, build_user_prompt(lead)])
            text = resp.text or ""
            subject, body = parse_output(text)
            out_rows.append({
                "name": lead["name"],
                "city": lead["city"],
                "category": lead["category"],
                "email_subject": subject,
                "email_body": body,
                "generated_at": time.strftime("%Y-%m-%d %H:%M"),
            })
            print(f"  [{i}/{len(todo)}] {lead['name']} → {subject[:60]}")
            time.sleep(1.2)  # gentle rate-limit for free tier
        except Exception as e:
            print(f"  [{i}] ERROR for {lead['name']}: {e}")

    save_pitches(out_rows)
    print(f"\n✓ Saved {len(out_rows)} pitches to {PITCHES_CSV}")


if __name__ == "__main__":
    main()
