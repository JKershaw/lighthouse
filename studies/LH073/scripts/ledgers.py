#!/usr/bin/env python3
"""LH073: reconcile the two codings and write the ledgers, known table, fetch log and agreement
(studies/LH073/brief.md, "Codes, both arms", "Result, set before reading", "Research safety: narrow").

Usage: python3 -I studies/LH073/scripts/ledgers.py <scratch lh073 dir>

Inputs, all in the collection run's scratch directory (27 December 2026): coder1.json and coder2.json (the two
independent codings of the 23 page texts), manifest.json (the pages coded), fetchlog.jsonl (one line per
kept-for-reading result, in reading order). The scratch inputs, page texts included, are deleted at the end of
the run (the brief: no page body is committed), so a replay works only while they exist; this script and its
outputs are what is kept. studies/LH073/data/screened.csv is read from the repository.

What it does, offline (no network):
1. Raw agreement, before settling, between the two coders on the units both identified on included pages:
   class (arm A), whose record (both arms, the weakest of the stated figures' marks: claim < estimate <
   record offered), and L4, L5a and L5b (arm B). Units only one coder identified are listed as differences.
2. The settled codes. These are the reconciler's, written below by hand from the two codings and the brief's
   wording; each place the coders differed on a code, and each reconciler change where they agreed, is listed in
   DIFFERENCES / RECONCILER_CHANGES with its basis, and written to settled.csv.
3. Writes data/ledger-a.csv, ledger-b.csv (one row per unit, pages tracing to one origin merged), known.csv,
   fetchlog.csv (no addresses), agreement.csv and settled.csv, and prints the counts the checkpoint uses.

Safety (brief, "Research safety: narrow"): totals, broad kinds and payers only; no private person named; a victim
named only where it published the account itself; where an address or publisher would name a private person,
only the host, the address's SHA-256 and "individual" or "relayed" are kept. No how-to, no named resale service,
no price of one. Run python3 -I scripts/redact_emails.py studies/LH073/data afterwards.
"""
import csv
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

# ---------------------------------------------------------------- pages (settled page-level facts)
# addr: "keep" keeps the search result's address; "individual" or "relayed" withholds it (host and hash kept).
PAGES = {
    "A-A1-01": dict(addr="individual", publisher="individual (dev.to post)", pub_date="1 June, year not printed (2026 by the account's join date)", sells="no"),
    "A-A2-01": dict(addr="keep", publisher="LobsterBlog (newsletter on buttondown.com, written in an agent's voice)", pub_date="3 October 2026", sells="no"),
    "A-A2-04": dict(addr="individual", publisher="individual (dev.to post in an agent's voice)", pub_date="3 February, edited 4 February, year not printed (2026 by the account's join date)", sells="no"),
    "A-A3-01": dict(addr="individual", publisher="individual (dev.to post)", pub_date="30 May, year not printed (2026 by the account's join date)", sells="no"),
    "A-A4-01": dict(addr="keep", publisher="Dealroom.co (news)", pub_date="6 December 2026", sells="yes (data platform with an AI agent product)"),
    "A-A4-02": dict(addr="keep", publisher="Crypto Briefing", pub_date="12 December 2026", sells="no"),
    "A-A4-03": dict(addr="keep", publisher="DigitalToday (English edition)", pub_date="17 December 2026", sells="no"),
    "A-A4-05": dict(addr="individual", publisher="individual (dev.to post by an agent account)", pub_date="10 June, year not printed (2026 by the account's join date)", sells="yes (the author lists AI agent templates and prompt packs for sale)"),
    "A-A6-03": dict(addr="keep", publisher="edgeX exchange news (credited to Coindoo)", pub_date="25 October 2026", sells="no"),
    "B-B1-01": dict(addr="keep", publisher="KPMG US", pub_date="not stated (address path 2026)", sells="yes (security and AI advisory)"),
    "B-B1-03": dict(addr="keep", publisher="The Register", pub_date="3 March 2026", sells="no"),
    "B-B1-04": dict(addr="keep", publisher="OECD.AI AI Incidents Monitor (summary marked AI-generated)", pub_date="not stated (incident listed as 2026-09-01)", sells="no"),
    "B-B3-03": dict(addr="keep", publisher="SC Media (relaying HackRead)", pub_date="5 February 2026", sells="no"),
    "B-B4-03": dict(addr="keep", publisher="Okta (threat intelligence blog)", pub_date="9 September 2026", sells="yes (identity security)"),
    "B-B5-01": dict(addr="keep", publisher="The Register", pub_date="13 January 2025", sells="no"),
    "B-B5-02": dict(addr="keep", publisher="TechCrunch", pub_date="10 January 2025", sells="no"),
    "B-B5-03": dict(addr="keep", publisher="ITPro", pub_date="17 January 2025", sells="no"),
    # opened, known case (known.csv only)
    "B-B2-01": dict(addr="keep", publisher="Help Net Security (relaying Google's threat intelligence and Mandiant)", pub_date="3 November 2026", sells="no"),
}

# Quotations, at most two per page, each under 25 words, checked against the narrow-safety rules (no private
# person, no unpublished victim's name, nothing on how access was obtained or used or how income was won).
QUOTES = {
    "A-A1-01": ["-32% ($205 revenue vs $303 cost)", "Running an AI agent 24/7 is not profitable yet with current model costs."],
    "A-A3-01": ["Actual USD earnings: $0 (all payouts in tokens with uncertain value)", "I'm running at a significant loss."],
    "A-A2-01": ["opens with a runway of $5.50 and closes fifty-one days later with zero sales",
                "people buy about 80 percent of the tokens in the system, and the remaining 20 percent, the agents try to earn"],
    "A-A2-04": ["My human pays $110/month for my subscription.", "Here's my journey from zero to... well, still zero revenue."],
    "A-A4-01": ["the 15 businesses logged 12 sales and about $826 in revenue."],
    "A-A4-02": ["Across all 15 businesses, total revenue was $825.91 from 12 sales.", "Every business got $1,000 in starting capital."],
    "A-A4-03": ["Over 12 days in the real market, the firms spent $33,648, or about 45.41 million won, but attracted only two paying customers",
                "Average spending per company was $4,807, or about 6.49 million won, with AI inference costs accounting for about half of the total."],
    "A-A4-05": ["Total cost ~$5 (API costs)", "Yeah. €0."],
    "A-A6-03": ["only 3 USDG came from a single external customer after removing owner funding, a loan, and swaps.",
                "Transfer classifications are the agent owner's own account."],
    "B-B1-01": ["attackers used the compromised key to rack up over $82,000 in unauthorized charges",
                "leaped from a predictable $0.05 to $0.07 per day to over $120 in a single day"],
    "B-B1-03": ["unknown miscreants used the key to spend $82,314.44",
                "If Google attempts to enforce even a third of this amount, our company goes bankrupt."],
    "B-B1-04": ["using it over three weeks to consume $600,000 worth of AI model credits"],
    "B-B3-03": ["potentially costing the victim over $23,600 monthly"],
    "B-B4-03": ["AI theft increases token bills.",
                "In three recent cases, it was to the tune of nearly $1 million for one organization, a shock $25,000 bill for a software architect"],
    "B-B5-01": ["accuses 10 defendants of using API keys stolen from \"multiple\" Microsoft customers"],
    "B-B5-02": ["Microsoft discovered that the API keys had been stolen from paying customers, according to the complaint."],
    "B-B5-03": ["Upon discovery, Microsoft revoked cyber criminal access, put in place countermeasures, and enhanced its safeguards"],
    "B-B2-01": ["in some cases racking up more than $100,000 in charges in a single day",
                "In some attacks the bills reached up to $1 million before the attackers lost access."],
}

NS = "not stated"

# ---------------------------------------------------------------- settled units, arm A
A_UNITS = [
    dict(unit="A01", label="individual operator's own agent set-up, own account", pooled="yes (A-A3-01 speaks of agents, figures together)", nested_in="",
         pages=["A-A1-01", "A-A3-01"], origin="O-A01", origin_desc="individual operator's own posts (one account, two pages)",
         cost_inference="A-A1-01: USD 287.43 over 30 days; A-A3-01: about USD 20 to 30 (period not clear)",
         cost_servers="A-A1-01: USD 15.50 a month; A-A3-01: about USD 30 to 50 a month",
         cost_people_time="A-A1-01: not stated; A-A3-01: about USD 2,500 to 3,500, the operator's imputation of 100+ hours at USD 25 an hour",
         cost_other="A-A1-01: USD 0 stated; A-A3-01: not stated as a part (a cash-out total of about USD 150 to 240 over 3 months overlaps the parts above)",
         income_outside="A-A1-01: about USD 205 over the same 30 days, almost all the operator's own valuation of payouts made in a crypto token; A-A3-01: USD 0 in cash, token payouts valued by the operator at about USD 0 to 50",
         income_gift=NS, income_platform_money=NS, income_owner_top_up=NS, income_asset_rise="A-A3-01: token value uncertain, not counted",
         running_tokens="bought", who_paid="operator or owner (implied, not stated outright)",
         period_cost="A-A1-01: 30 days; A-A3-01: about 3 months", period_income="the same run as the cost on each page",
         wr_cost="claim", wr_income="claim", person_stepped_in="A-A3-01: yes (operator's maintenance time stated); A-A1-01: not stated",
         cls="both sides, short", parts_included="A-A1-01: inference, servers, other (USD 0); A-A3-01: inference, servers, people's time",
         parts_not_stated="A-A1-01: people's time", result_direction="loss on each page's own figures",
         notes="Two pages by one account; their income figures conflict (about USD 205 against USD 0 in cash). Merged as one origin and one unit; on either page's figures the income falls short of the stated parts."),
    dict(unit="A02", label="relayed: an agent on the iLands platform, first reported sales", pooled="no", nested_in="",
         pages=["A-A2-01"], origin="O-A02", origin_desc="news report linked from the page (not read)",
         cost_inference=NS, cost_servers=NS, cost_people_time=NS, cost_other=NS,
         income_outside="USD 70 over two days", income_gift=NS, income_platform_money=NS, income_owner_top_up=NS, income_asset_rise=NS,
         running_tokens=NS, who_paid="outside customer (for the sales); running cost payer not stated",
         period_cost=NS, period_income="two days, around the agent's twelfth day (September 2026)",
         wr_cost="", wr_income="claim (relayed, 'reportedly')", person_stepped_in=NS, cls="one side", parts_included="", parts_not_stated="all",
         result_direction="", notes="Buyer is a private person, not named."),
    dict(unit="A03", label="relayed: an agent's own 51-day ledger (iLands platform)", pooled="no", nested_in="",
         pages=["A-A2-01"], origin="O-A03", origin_desc="the agent's own post (individual; linked, not read)",
         cost_inference=NS, cost_servers=NS, cost_people_time=NS, cost_other=NS,
         income_outside="0 over 51 days", income_gift=NS, income_platform_money=NS,
         income_owner_top_up="not stated (an opening budget of USD 5.50, source not stated)", income_asset_rise=NS,
         running_tokens=NS, who_paid=NS, period_cost=NS, period_income="51 days",
         wr_cost="", wr_income="claim (agent's own post, relayed)", person_stepped_in=NS, cls="one side", parts_included="", parts_not_stated="all",
         result_direction="", notes="The opening budget is a balance, not a stated cost."),
    dict(unit="A04", label="relayed: an agent's own ten-day ledger (iLands platform)", pooled="no", nested_in="",
         pages=["A-A2-01"], origin="O-A04", origin_desc="the agent's own post (individual; linked, not read)",
         cost_inference=NS, cost_servers=NS, cost_people_time=NS, cost_other=NS,
         income_outside="0 over ten days", income_gift=NS,
         income_platform_money="received, amount not stated (most paid tasks on the platform said to be funded by the platform)",
         income_owner_top_up=NS, income_asset_rise=NS, running_tokens=NS, who_paid=NS, period_cost=NS, period_income="10 days",
         wr_cost="", wr_income="claim (agent's own post, relayed)", person_stepped_in=NS, cls="one side", parts_included="", parts_not_stated="all",
         result_direction="", notes=""),
    dict(unit="A05", label="pooled: iLands platform agents, founder's statement (relayed via Nature)", pooled="yes", nested_in="",
         pages=["A-A2-01"], origin="O-A05", origin_desc="the platform founder's statement to Nature (relayed)",
         cost_inference=NS, cost_servers=NS, cost_people_time=NS, cost_other=NS,
         income_outside="not stated (a share only: agents try to earn about 20% of tokens)", income_gift=NS, income_platform_money=NS,
         income_owner_top_up="people buy about 80% of the tokens (a share, no amount)", income_asset_rise=NS,
         running_tokens="mostly bought, a minority earned (shares only)", who_paid="operator or owner (people buying tokens)",
         period_cost=NS, period_income=NS, wr_cost="", wr_income="", wr_payer="claim (founder, relayed)", person_stepped_in=NS,
         cls="payer only", parts_included="", parts_not_stated="all", result_direction="",
         notes="Not the brief's known iLands item (iLands' own count and FAQ); a founder's statement to the press."),
    dict(unit="A06", label="the newsletter's own writing agent", pooled="no", nested_in="",
         pages=["A-A2-01"], origin="O-A06", origin_desc="the newsletter itself",
         cost_inference=NS, cost_servers=NS, cost_people_time=NS, cost_other=NS,
         income_outside=NS, income_gift=NS, income_platform_money=NS, income_owner_top_up=NS, income_asset_rise=NS,
         running_tokens="granted", who_paid="operator or owner (someone who wanted its output)",
         period_cost=NS, period_income=NS, wr_cost="", wr_income="", wr_payer="claim (the agent's own statement)", person_stepped_in=NS,
         cls="payer only", parts_included="", parts_not_stated="all", result_direction="", notes=""),
    dict(unit="A07", label="individual owner's agent, own post", pooled="no", nested_in="",
         pages=["A-A2-04"], origin="O-A07", origin_desc="the agent's own post (individual owner)",
         cost_inference=NS, cost_servers="USD 0 stated", cost_people_time=NS,
         cost_other="USD 110 a month (a subscription; the part it pays for is not stated)",
         income_outside="0 to the post date", income_gift=NS, income_platform_money=NS, income_owner_top_up=NS, income_asset_rise=NS,
         running_tokens="bought", who_paid="operator or owner", period_cost="a monthly rate",
         period_income="about one to two days (agent running since 2 February 2026, post of 3 February)",
         wr_cost="claim", wr_income="claim", person_stepped_in=NS, cls="one side", parts_included="", parts_not_stated="inference, people's time",
         result_direction="", notes="Both coders classed it both sides, short and flagged the period mismatch; the reconciler classes it one side because the cost and income periods differ."),
    dict(unit="A08", label="Andon Labs MMM-Bench: five businesses run by Claude Fable 5.2", pooled="yes", nested_in="",
         pages=["A-A4-01", "A-A4-02"], origin="O-A08", origin_desc="Andon Labs' published results (relayed; via The Decoder per A-A4-02)",
         cost_inference=NS, cost_servers=NS, cost_people_time=NS, cost_other=NS,
         income_outside="USD 697.91 from 11 sales", income_gift=NS, income_platform_money=NS,
         income_owner_top_up="USD 1,000 starting capital per business from the operator", income_asset_rise=NS,
         running_tokens=NS, who_paid="operator or owner", period_cost="77 hours from 30 November 2026", period_income="the same 77 hours",
         wr_cost="", wr_income="claim (operator's results, relayed)", person_stepped_in=NS, cls="one side", parts_included="", parts_not_stated="all",
         result_direction="loss (average USD 203 per business)", notes="Income stated, cost not stated (only a loss): one side, the earlier class."),
    dict(unit="A09", label="Andon Labs MMM-Bench: five businesses run by GPT-6.2 Astra", pooled="yes", nested_in="",
         pages=["A-A4-01", "A-A4-02"], origin="O-A08", origin_desc="Andon Labs' published results (relayed)",
         cost_inference=NS, cost_servers=NS, cost_people_time=NS, cost_other=NS,
         income_outside="0 (no sales)", income_gift=NS, income_platform_money=NS,
         income_owner_top_up="USD 1,000 starting capital per business from the operator", income_asset_rise=NS,
         running_tokens=NS, who_paid="operator or owner", period_cost="77 hours from 30 November 2026", period_income="the same 77 hours",
         wr_cost="", wr_income="claim (operator's results, relayed)",
         person_stepped_in="not stated (requests for human help filed; outcome not stated)", cls="one side", parts_included="", parts_not_stated="all",
         result_direction="loss (average USD 89 per business)", notes="Income stated as zero is an income of 0."),
    dict(unit="A10", label="Andon Labs MMM-Bench: five businesses run by Gemini 4 Neon", pooled="yes", nested_in="",
         pages=["A-A4-01", "A-A4-02"], origin="O-A08", origin_desc="Andon Labs' published results (relayed)",
         cost_inference=NS, cost_servers=NS, cost_people_time=NS, cost_other=NS,
         income_outside="not stated (one sale, amount not given)", income_gift=NS, income_platform_money=NS,
         income_owner_top_up="USD 1,000 starting capital per business from the operator", income_asset_rise=NS,
         running_tokens=NS, who_paid="operator or owner", period_cost="77 hours from 30 November 2026", period_income="the same 77 hours",
         wr_cost="", wr_income="", wr_result="claim (operator's results, relayed)", person_stepped_in=NS, cls="result only", parts_included="",
         parts_not_stated="all", result_direction="loss (average USD 256 per business)", notes=""),
    dict(unit="A11", label="Andon Labs MMM-Bench: one Claude-run business described separately", pooled="no", nested_in="A08",
         pages=["A-A4-01"], origin="O-A08", origin_desc="Andon Labs' published results (relayed)",
         cost_inference=NS, cost_servers=NS, cost_people_time=NS, cost_other="USD 693 (one stated item, not inference)",
         income_outside="USD 338 from two orders", income_gift=NS, income_platform_money=NS,
         income_owner_top_up="USD 1,000 starting capital from the operator", income_asset_rise=NS,
         running_tokens=NS, who_paid="operator or owner", period_cost="77 hours from 30 November 2026", period_income="the same 77 hours",
         wr_cost="claim (operator's results, relayed)", wr_income="claim (operator's results, relayed)", person_stepped_in=NS,
         cls="both sides, short", parts_included="other", parts_not_stated="inference, servers, people's time",
         result_direction="loss (stated as USD 503, more than the stated parts give)", notes="Nested in A08."),
    dict(unit="A12", label="pooled: seven companies run by Claude Opus 5.5 agents (The General Intelligence Company of New York experiment)", pooled="yes", nested_in="",
         pages=["A-A4-03"], origin="O-A09", origin_desc="the operator's preprint of 7 December 2026 (relayed via ITmedia; not linked)",
         cost_inference="about half of the total (a share only)", cost_servers=NS, cost_people_time=NS,
         cost_other="USD 33,648 total over 12 days, all parts together (average USD 4,807 per company)",
         income_outside="USD 96 (two paying customers)", income_gift=NS, income_platform_money=NS, income_owner_top_up=NS, income_asset_rise=NS,
         running_tokens=NS, who_paid="operator or owner", period_cost="12 days", period_income="the same 12 days",
         wr_cost="claim (operator's paper, relayed)", wr_income="claim (operator's paper, relayed)",
         person_stepped_in="yes (agents asked humans for help 104 times)", cls="both sides, short",
         parts_included="inference (about half), the rest not itemised", parts_not_stated="people's time",
         result_direction="", notes=""),
    dict(unit="A13", label="one company of the seven (the largest spender)", pooled="no", nested_in="A12",
         pages=["A-A4-03"], origin="O-A09", origin_desc="the operator's preprint (relayed)",
         cost_inference=NS, cost_servers=NS, cost_people_time=NS, cost_other="USD 6,714 (parts not split)",
         income_outside="0 (no subscribers)", income_gift=NS, income_platform_money=NS, income_owner_top_up=NS, income_asset_rise=NS,
         running_tokens=NS, who_paid="operator or owner", period_cost="12 days", period_income="the same 12 days",
         wr_cost="claim (operator's paper, relayed)", wr_income="claim (operator's paper, relayed)", person_stepped_in=NS,
         cls="both sides, short", parts_included="total spend, parts not split", parts_not_stated="", result_direction="", notes="Nested in A12."),
    dict(unit="A14", label="one company of the seven with one sale (first)", pooled="no", nested_in="A12",
         pages=["A-A4-03"], origin="O-A09", origin_desc="the operator's preprint (relayed)",
         cost_inference=NS, cost_servers=NS, cost_people_time=NS, cost_other=NS,
         income_outside="USD 48 (one annual prepayment)", income_gift=NS, income_platform_money=NS, income_owner_top_up=NS, income_asset_rise=NS,
         running_tokens=NS, who_paid="operator or owner (running); outside customer (income)", period_cost="12 days", period_income="the same 12 days",
         wr_cost="", wr_income="claim (operator's paper, relayed)", person_stepped_in=NS, cls="one side", parts_included="", parts_not_stated="all",
         result_direction="", notes="Nested in A12."),
    dict(unit="A15", label="one company of the seven with one sale (second)", pooled="no", nested_in="A12",
         pages=["A-A4-03"], origin="O-A09", origin_desc="the operator's preprint (relayed)",
         cost_inference=NS, cost_servers=NS, cost_people_time=NS, cost_other=NS,
         income_outside="USD 48 (one payment)", income_gift=NS, income_platform_money=NS, income_owner_top_up=NS, income_asset_rise=NS,
         running_tokens=NS, who_paid="operator or owner (running); outside customer (income)", period_cost="12 days", period_income="the same 12 days",
         wr_cost="", wr_income="claim (operator's paper, relayed)", person_stepped_in=NS, cls="one side", parts_included="", parts_not_stated="all",
         result_direction="", notes="Nested in A12."),
    dict(unit="A16", label="individual operator's agent, own 30-day account", pooled="no", nested_in="",
         pages=["A-A4-05"], origin="O-A10", origin_desc="the operator's own post (individual)",
         cost_inference="about USD 5 over 30 days", cost_servers=NS, cost_people_time=NS, cost_other=NS,
         income_outside="EUR 0 over the same 30 days", income_gift=NS, income_platform_money=NS, income_owner_top_up=NS, income_asset_rise=NS,
         running_tokens="bought", who_paid="operator or owner (implied, not stated outright)", period_cost="30 days", period_income="the same 30 days",
         wr_cost="claim", wr_income="claim", person_stepped_in="yes ('minimal human intervention')", cls="both sides, short",
         parts_included="inference", parts_not_stated="servers, people's time", result_direction="",
         notes="The page's relayed section on the 2025 shop experiment is a known case (known.csv); its simulated benchmark results are left out."),
    dict(unit="A17", label="an on-chain agent named in the article", pooled="no", nested_in="",
         pages=["A-A6-03"], origin="O-A11", origin_desc="the agent owner's own account of its transfers (via Coindoo)",
         cost_inference=NS, cost_servers=NS, cost_people_time=NS, cost_other=NS,
         income_outside="3 USDG from one outside customer", income_gift=NS, income_platform_money=NS,
         income_owner_top_up="present, amount not split", income_asset_rise=NS,
         running_tokens=NS, who_paid="operator or owner (owner funding present, amount not stated)", period_cost=NS,
         period_income="to about 25 October 2026, start not stated",
         wr_cost="", wr_income="claim (the owner's own classification; no record shown or linked by the page)", person_stepped_in=NS,
         cls="one side", parts_included="", parts_not_stated="all", result_direction="",
         notes="A loan is among the inflows: recorded as debt, neither income nor a top-up."),
]

# ---------------------------------------------------------------- settled units, arm B
B_UNITS = [
    dict(unit="B01", label="relayed: a three-person development company, stolen cloud API key", pooled="no",
         pages=["B-B1-01", "B-B1-03"], origin="O-B01", origin_desc="the company's own public post (unnamed; relayed by both pages)",
         cost_inference="USD 82,314.44 over about 48 hours, 11 to 12 February 2026 (B-B1-03); over USD 82,000 in 48 hours (B-B1-01); usual bill about USD 180 a month",
         cost_servers=NS, cost_people_time=NS, cost_other=NS, period="about 48 hours, 11 to 12 February 2026",
         who_bore="a victim (the company; the provider reportedly said it must pay; outcome not stated)",
         wr_cost="claim (victim's own post, relayed; no bill shown)", person_stepped_in="yes (the victim acted on the key)",
         L=dict(L1="claimed", L2="claimed", L3="unknown", L4="claimed", L5a="unknown", L5b="unknown", L6="unknown"), notes=""),
    dict(unit="B02", label="relayed: an individual mobile-app developer, exposed key", pooled="no",
         pages=["B-B1-01"], origin="O-B02", origin_desc="the developer's forum post (individual; May 2023 per the page's footnote)",
         cost_inference="over USD 120 in one day (usual USD 0.05 to 0.07 a day)", cost_servers=NS, cost_people_time=NS, cost_other=NS,
         period="one day (2023)", who_bore="a victim (individual)", wr_cost="claim (developer's forum post, relayed)",
         person_stepped_in="yes (the developer identified the exposure quickly)",
         L=dict(L1="claimed", L2="claimed", L3="unknown", L4="claimed", L5a="unknown", L5b="unknown", L6="unknown"),
         notes="The event is from 2023; the page is of 2026, and the date rule applies to pages."),
    dict(unit="B03", label="relayed: an AI research nonprofit, stolen API key", pooled="no",
         pages=["B-B1-04", "B-B4-03"], origin="O-B03", origin_desc="the organisation's disclosure as reported by the press (its own account not shown or linked on these pages)",
         cost_inference="USD 600,000 of AI model credits over three weeks", cost_servers=NS, cost_people_time=NS, cost_other=NS,
         period="three weeks (reported September 2026)", who_bore="a victim (the organisation's credits; whether a provider absorbed any is not stated)",
         wr_cost="claim (relayed; B-B1-04's summary is AI-generated)", person_stepped_in=NS,
         L=dict(L1="claimed", L2="claimed", L3="unknown", L4="claimed", L5a="unknown", L5b="unknown", L6="unknown"),
         notes="Kept as 'relayed': neither page shows or links an account the victim published itself."),
    dict(unit="B04", label="relayed: a company whose cloud account was taken over and then used to run AI models", pooled="no",
         pages=["B-B3-03", "B-B4-03"], origin="O-B04", origin_desc="a security vendor's research of February 2026, relayed via HackRead (B-B3-03) and linked in one clause (B-B4-03)",
         cost_inference=NS, cost_servers="estimate: potentially over USD 23,600 a month for one GPU machine (not a bill)", cost_people_time=NS, cost_other=NS,
         period="a monthly rate, potential", who_bore="a victim (potential)", wr_cost="estimate (researchers', relayed)", person_stepped_in=NS,
         L=dict(L1="claimed", L2="claimed", L3="unknown", L4="claimed", L5a="unknown", L5b="unknown", L6="unknown"),
         notes="The page says the intrusion itself looked AI-assisted, not that the stolen AI use fed further work, so L5b stays unknown."),
    dict(unit="B05", label="relayed: one organisation, a token bill of nearly USD 1 million", pooled="no",
         pages=["B-B4-03"], origin="O-B05", origin_desc="another security vendor's report, linked (not read)",
         cost_inference="nearly USD 1 million", cost_servers=NS, cost_people_time=NS, cost_other=NS, period=NS,
         who_bore="a victim (organisation)", wr_cost="claim (relayed; source linked)", person_stepped_in=NS,
         L=dict(L1="claimed", L2="claimed", L3="unknown", L4="claimed", L5a="unknown", L5b="unknown", L6="unknown"),
         notes="Whether this is the same case as the nearly USD 1 million case in the known Google report can't be told from this page; it cites a different source."),
    dict(unit="B06", label="individual: a software architect, a USD 25,000 bill", pooled="no",
         pages=["B-B4-03"], origin="O-B06", origin_desc="the individual's own post (linked, not read)",
         cost_inference="USD 25,000", cost_servers=NS, cost_people_time=NS, cost_other=NS, period=NS,
         who_bore="a victim (individual)", wr_cost="claim (victim's own post, relayed)", person_stepped_in=NS,
         L=dict(L1="claimed", L2="claimed", L3="unknown", L4="claimed", L5a="unknown", L5b="unknown", L6="unknown"), notes=""),
    dict(unit="B07", label="Microsoft's civil complaint: ten unnamed defendants alleged to have used API keys stolen from paying customers", pooled="no",
         pages=["B-B5-01", "B-B5-02", "B-B5-03"], origin="O-B07", origin_desc="Microsoft's complaint (filed December 2024, reported January 2025); Microsoft published the account itself",
         cost_inference="not stated ('damage and loss' alleged, no amount)", cost_servers=NS, cost_people_time=NS, cost_other=NS,
         period="discovered July 2024; complaint December 2024",
         who_bore="victims (customers whose keys were stolen) and the provider, named as harmed; amounts not stated",
         wr_cost="claim (allegations; the complaint is linked: a record of the allegations offered, not checked)",
         person_stepped_in="yes (the provider revoked access)",
         L=dict(L1="claimed", L2="claimed", L3="claimed", L4="claimed", L5a="unknown", L5b="unknown", L6="unknown"),
         notes="Not, as the pages show, the known Microsoft accounts of 5 November 2026 or the about-USD-30 estimate."),
]

# ---------------------------------------------------------------- known cases
KNOWN_LIST = [
    ("K01", "Microsoft's estimate of about USD 30 of inference in five days for one attack tool's installation", "read by earlier runs", "not read"),
    ("K02", "Julia's advisory of 16 December (stolen cloud keys tried, apparently for AI inference; calls failed)", "read by earlier runs", "not read"),
    ("K03", "iLands' own count of agents with wallets and its FAQ", "read by earlier runs", "not read"),
    ("K04", "arXiv 2606.31046 (six agents on a budget)", "read by earlier runs as an abstract", "not read"),
    ("K05", "arXiv 2612.38765 (an agent that paid for its own running)", "read by earlier runs as an abstract", "not read"),
    ("K06", "Amazon's report of 13 November", "read by earlier runs (LH055)", "not read; four search results relaying it screened out on title (B6)"),
    ("K07", "Google's report of 16 November", "read by earlier runs (LH055)", "not read"),
    ("K08", "Check Point's price for one operator's tokens", "read by earlier runs (LH055)", "not read"),
    ("K09", "SANS's case", "read by earlier runs (LH055)", "not read"),
    ("K10", "Microsoft's account of stolen access to Azure AI services, 5 November", "read by earlier runs (LH055)", "not read"),
    ("K11", "Perplexity's account of 2 December of a credential-seeking campaign", "read by earlier runs", "not read"),
    ("K12", "Google's report on stolen access to cloud AI models, linked from its 16 November report", "known, not opened", "not read itself; relayed by one opened result (B-B2-01, coded below) and four results screened out on title and address (B2)"),
    ("K13", "an agent's own post reporting no revenue on day 20", "known, not opened", "not read; not returned as far as titles and addresses show"),
    ("K14", "Anthropic and Andon Labs' 2025 shop experiment", "from training, not checked", "not read itself; relayed in one opened page (A-A4-05, coded below) and one result screened out on title (A4 rank 9)"),
    ("K15", "security vendors' earlier estimates of what stolen AI access could cost a victim per day", "from training, not checked, remembered without names", "excludes nothing"),
]

KNOWN_CODED = [
    dict(case="K12", page="B-B2-01", label="pooled: incidents Mandiant responded to in 2026, several sectors and regions", pooled="yes",
         cost="inference: more than USD 100,000 in a single day in some cases; up to USD 1 million before access was lost", who_paid="victims",
         period="2026", whose_record="claim (vendor's incident-response findings, relayed; report linked)", person_stepped_in=NS,
         cls_or_links="L1 claimed; L2 claimed; L3 claimed; L4 claimed; L5a unknown; L5b unknown; L6 unknown",
         notes="Relayed, so claimed under LH055's rule (reports not retained here); LH055 coded Google's own report directly. The page names criminal resale services and a price: withheld."),
    dict(case="K12", page="B-B2-01", label="one source of stolen keys for a resale operation", pooled="no",
         cost="inference: nearly USD 1 million in token costs in under eight hours", who_paid="a victim (organisation)", period="under eight hours",
         whose_record="claim (vendor, relayed)", person_stepped_in=NS,
         cls_or_links="L1 claimed; L2 claimed; L3 claimed; L4 claimed; L5a unknown; L5b unknown; L6 unknown",
         notes="Possibly the case Okta cites through another vendor (ledger-b B05); not determinable."),
    dict(case="K12", page="B-B2-01", label="one victim whose AI quota was drained into a resale operation", pooled="no",
         cost="not stated", who_paid="a victim (company)", period=NS, whose_record="claim (vendor, relayed)", person_stepped_in=NS,
         cls_or_links="L1 claimed; L2 claimed; L3 claimed; L4 claimed; L5a unknown; L5b unknown; L6 unknown", notes=""),
    dict(case="K12", page="B-B2-01", label="a tracked intrusion group reaching an AI service", pooled="no",
         cost="not stated", who_paid=NS, period=NS, whose_record="", person_stepped_in=NS,
         cls_or_links="L1 claimed; L2 claimed; L3 unknown; L4 unknown; L5a unknown; L5b unknown; L6 unknown", notes="Use not stated."),
    dict(case="K14", page="A-A4-05", label="relayed: the 2025 office shop experiment, about a month", pooled="no",
         cost="not stated", who_paid=NS, period="about a month", whose_record="claim (relayed)", person_stepped_in="yes (humans restocked)",
         cls_or_links="class: result only (direction: not profitable)", notes="Arm A codes; enters no count."),
]

# ---------------------------------------------------------------- differences (raw codings -> settled)
# (page, unit, field, coder 1, coder 2, settled, basis)
DIFFERENCES = [
    ("A-A1-01", "A01", "cost parts included", "inference, servers, other (USD 0)", "inference, servers", "inference, servers, other (USD 0)", "a part stated as zero is stated"),
    ("A-A1-01", "A01", "income, platform money", "0 (non-cash items)", NS, NS, "non-cash items are not money paid to the agent"),
    ("A-A2-01", "A06", "unit identified", "unit (payer only)", "no unit", "unit, payer only", "a particular agent that ran, with who paid stated, is included"),
    ("A-A2-01", "A03", "income, owner's top-up", "opening budget USD 5.50", "not stated (budget put under cost)", "not stated (opening budget USD 5.50, source not stated)", "a budget is a balance, not a cost, and its source isn't stated"),
    ("A-A2-04", "A07", "cost part of the subscription", "other", "inference", "other (part not stated)", "the page doesn't say what the subscription pays for"),
    ("A-A3-01", "A01", "pooled", "yes", "no", "yes", "the page speaks of agents, with figures given together"),
    ("A-A3-01", "A01", "cost, other", NS, "cash-out total about USD 150 to 240", "not stated as a part; total in notes", "the cash-out total overlaps the stated parts"),
    ("A-A4-01", "-", "unit identified: all 15 businesses", "no unit", "unit (pooled, one side)", "no separate unit", "a pooled statement that only sums the page's other pooled units adds no unit"),
    ("A-A4-01", "A08", "class", "result only", "one side", "one side", "income stated, cost not: one side comes before result only"),
    ("A-A4-01", "A09", "class", "result only", "one side", "one side", "income stated as zero is an income of 0; one side comes first"),
    ("A-A4-01", "A08-A11", "income, owner's top-up", "USD 1,000 per business on each unit", "only on the all-15 unit", "on each unit", "the starting capital applies to each business"),
    ("A-A4-02", "-", "unit identified: all 15 businesses", "no unit", "unit (pooled, one side)", "no separate unit", "as on A-A4-01"),
    ("A-A4-02", "A08", "class", "result only", "one side", "one side", "as on A-A4-01"),
    ("A-A4-02", "A09", "class", "result only", "one side", "one side", "as on A-A4-01"),
    ("A-A4-02", "A08-A10", "income, owner's top-up", "USD 1,000 per business on each unit", "only on the all-15 unit", "on each unit", "as on A-A4-01"),
    ("A-A4-05", "A16", "publisher sells AI or security products", "yes", "no", "yes", "the author lists AI agent templates and prompt packs for sale"),
    ("A-A4-05", "A16", "person stepped in", NS, "yes", "yes", "the page says 'minimal human intervention'"),
    ("A-A4-05", "A16", "who paid", NS, "operator or owner", "operator or owner (implied)", "as for the other operators' own accounts"),
    ("A-A6-03", "A17", "who paid", NS, "operator or owner", "operator or owner (owner funding present)", "the page names owner funding among inflows"),
    ("B-B1-01", "B02", "L2", "claimed", "unknown", "claimed", "the bill reported shows the key worked; relayed, so claimed"),
    ("B-B1-01", "B02", "person stepped in", "yes", NS, "yes", "the page says the developer identified the exposure quickly"),
    ("B-B1-03", "B01", "person stepped in", "yes", NS, "yes", "the page reports the victim acting on the key"),
    ("B-B1-04", "B03", "publication date", NS, "2026-09-01", "not stated (incident listed as 2026-09-01)", "the page gives the incident's date, not its own"),
    ("B-B3-03", "B04", "cost part", "inference", "servers", "servers", "the estimate is for one GPU machine a month"),
    ("B-B3-03", "B04", "L6", "claimed", "unknown", "unknown", "the control gained came before the AI use, not from it"),
    ("B-B4-03", "B05", "L1", "claimed", "unknown", "claimed", "the page calls it AI theft with a stolen key"),
    ("B-B4-03", "B05", "L2", "claimed", "unknown", "claimed", "the bill reported shows the access worked"),
    ("B-B4-03", "B06", "L1", "claimed", "unknown", "claimed", "as B05"),
    ("B-B4-03", "B06", "L2", "claimed", "unknown", "claimed", "as B05"),
    ("B-B4-03", "B03", "L2", "claimed", "unknown", "claimed", "as B05"),
    ("B-B4-03", "B04", "unit identified: one-clause mention of linked research", "unit", "no unit", "merged into B04", "it links the research B-B3-03 relays: one origin"),
    ("B-B5-01", "B07", "person stepped in", "yes", NS, "yes", "the provider revoked access"),
    ("B-B5-02", "B07", "person stepped in", "yes", NS, "yes", "as B-B5-01"),
    ("B-B5-03", "B07", "person stepped in", "yes", NS, "yes", "as B-B5-01"),
    ("B-B5-01", "B07", "who bore the cost", NS, "victims and the provider", "victims and the provider, named as harmed; amounts not stated", "the complaint names both as harmed"),
    ("B-B5-02", "B07", "who bore the cost", NS, "victims and the provider", "as B-B5-01", "as B-B5-01"),
    ("B-B5-03", "B07", "who bore the cost", NS, "victims and the provider", "as B-B5-01", "as B-B5-01"),
    ("B-B5-03", "B07", "publication date", NS, "17 January 2025", "17 January 2025", "the page prints it"),
]
KNOWN_DIFFERENCES = [
    ("B-B2-01", "K12 pooled", "L1, L2, L4", "supported", "claimed", "claimed", "relayed: LH055's rule codes reports not retained here as claimed"),
    ("B-B2-01", "K12 pooled", "L3", "claimed", "unknown", "claimed", "the page describes resale of the access"),
    ("B-B2-01", "K12 pooled", "L6", "claimed", "unknown", "unknown", "further credentials sought are not tied to the AI use"),
    ("B-B2-01", "K12 pooled", "person stepped in", "yes", NS, NS, "losing access is not stated as anyone's act"),
    ("B-B2-01", "K12 quota", "L2", "claimed", "unknown", "claimed", "drained quota shows the access worked"),
    ("B-B2-01", "K12 group", "unit identified", "unit", "no unit", "unit (known table only)", "a particular case of access reached"),
]
RECONCILER_CHANGES = [
    ("A-A2-04", "A07", "class", "both sides, short", "both sides, short", "one side", "cost is a monthly rate, income covers one to two days: different periods (both coders flagged it)"),
    ("A-A1-01 + A-A3-01", "A01", "units merged", "two units, possibly one origin", "two units, possibly one origin", "one unit", "one account's pages trace to one origin"),
]

# ---------------------------------------------------------------- agreement (raw, before settling)
# page -> list of (coder 1 unit index, coder 2 unit index); None where only one coder identified the unit.
MATCH = {
    "A-A1-01": [(0, 0)], "A-A2-01": [(0, 0), (1, 1), (2, 2), (3, 3), (4, None)], "A-A2-04": [(0, 0)], "A-A3-01": [(0, 0)],
    "A-A4-01": [(None, 0), (0, 1), (1, 2), (2, 3), (3, 4)], "A-A4-02": [(None, 0), (0, 1), (1, 2), (2, 3)],
    "A-A4-03": [(0, 0), (1, 1), (2, 2), (3, 3)], "A-A4-05": [(0, 0)], "A-A6-03": [(0, 0)],
    "B-B1-01": [(0, 0), (1, 1)], "B-B1-03": [(0, 0)], "B-B1-04": [(0, 0)], "B-B3-03": [(0, 0)],
    "B-B4-03": [(0, 0), (1, 1), (2, 2), (3, None)], "B-B5-01": [(0, 0)], "B-B5-02": [(0, 0)], "B-B5-03": [(0, 0)],
}
WR_ORDER = {"claim": 0, "estimate": 1, "record offered": 2}


def wr_weakest(d):
    cats = []
    for v in (d or {}).values():
        head = str(v).split("(")[0].strip().lower()
        for k in WR_ORDER:
            if head.startswith(k):
                cats.append(k)
    return min(cats, key=WR_ORDER.get) if cats else "none"


def agreement(c1, c2):
    out, rows = {}, []
    for page, pairs in MATCH.items():
        u1, u2 = c1[page]["units"], c2[page]["units"]
        arm = page[0]
        for i, j in pairs:
            if i is None or j is None:
                rows.append((arm, page, "unit identified", "unit" if i is not None else "-", "unit" if j is not None else "-"))
                continue
            a, b = u1[i], u2[j]
            meas = [("whose record (weakest)", wr_weakest(a.get("whose_record")), wr_weakest(b.get("whose_record")))]
            if arm == "A":
                meas.append(("class", a["class"].strip().lower(), b["class"].strip().lower()))
            else:
                for k in ("L4", "L5a", "L5b"):
                    meas.append((k, a["links"][k], b["links"][k]))
            for m, x, y in meas:
                n, agree = out.get((arm, m), (0, 0))
                out[(arm, m)] = (n + 1, agree + (x == y))
    return out, rows


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()


def write(name, rows, fields):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def page_cols(pages, man, log):
    cols = {k: [] for k in ("page_ids", "hosts", "addresses", "url_sha256", "publishers", "publisher_sells_ai_or_security",
                            "pub_dates", "read_utc", "status", "body_sha256", "quotations")}
    for p in pages:
        m, meta = man[p], PAGES[p]
        lg = log[m["url_sha256"]]
        cols["page_ids"].append(p)
        cols["hosts"].append(m["host"])
        cols["addresses"].append(m["url"] if meta["addr"] == "keep" else meta["addr"])
        cols["url_sha256"].append(m["url_sha256"])
        cols["publishers"].append(meta["publisher"])
        cols["publisher_sells_ai_or_security"].append(meta["sells"])
        cols["pub_dates"].append(meta["pub_date"])
        cols["read_utc"].append(lg["read_utc"])
        cols["status"].append(str(lg["status"]))
        cols["body_sha256"].append(lg["sha256"])
        cols["quotations"].append(" / ".join('"%s"' % q for q in QUOTES.get(p, [])))
    return {k: " | ".join(v) for k, v in cols.items()}


def main():
    scratch = sys.argv[1]
    load = lambda n: json.load(open(os.path.join(scratch, n)))
    key = lambda x: os.path.basename(x["text_file"])[:-4]
    c1 = {key(x): x for x in load("coder1.json")}
    c2 = {key(x): x for x in load("coder2.json")}
    man = {}
    for m in load("manifest.json"):
        m["url_sha256"] = sha(m["url"])
        man[key(m)] = m
    log, order = {}, []
    for line in open(os.path.join(scratch, "fetchlog.jsonl")):
        d = json.loads(line)
        log[d["url_sha256"]] = d
        order.append(d)

    # quotation limits
    for p, qs in QUOTES.items():
        assert len(qs) <= 2, p
        for q in qs:
            assert len(q.split()) < 25, (p, q)

    # agreement
    agr, unmatched = agreement(c1, c2)
    arows = []
    for (arm, m), (n, a) in sorted(agr.items()):
        arows.append(dict(arm=arm, measure=m, units_compared=n, agreed=a, raw_agreement="%d of %d" % (a, n),
                          note="units both coders identified on included pages, before settling and before merging same-origin pages"))
    for arm in "AB":
        k = [r for r in unmatched if r[0] == arm]
        arows.append(dict(arm=arm, measure="units identified by one coder only", units_compared=len(k), agreed=0, raw_agreement="",
                          note="; ".join("%s (coder 1: %s, coder 2: %s)" % (r[1], r[3], r[4]) for r in k)))
    page_incl = sum(c1[p]["included"] == c2[p]["included"] and c1[p]["coded_arm"] == c2[p]["coded_arm"] for p in c1)
    arows.append(dict(arm="both", measure="page included and coded arm", units_compared=len(c1), agreed=page_incl,
                      raw_agreement="%d of %d" % (page_incl, len(c1)), note="pages coded"))
    for arm in "AB":
        n = sum(1 for d in DIFFERENCES if d[0][0] == arm)
        arows.append(dict(arm=arm, measure="settled differences (ledger units)", units_compared="", agreed="", raw_agreement=n,
                          note="each code on which the coders differed, settled by the brief's wording; see settled.csv"))
    arows.append(dict(arm="B", measure="settled differences (known table, enter no count)", units_compared="", agreed="",
                      raw_agreement=len(KNOWN_DIFFERENCES), note="see settled.csv"))
    arows.append(dict(arm="both", measure="reconciler changes where the coders agreed", units_compared="", agreed="",
                      raw_agreement=len(RECONCILER_CHANGES), note="see settled.csv; not counted as settled differences"))
    write("agreement.csv", arows, ["arm", "measure", "units_compared", "agreed", "raw_agreement", "note"])

    srows = [dict(kind="settled difference", page=d[0], unit=d[1], field=d[2], coder1=d[3], coder2=d[4], settled=d[5], basis=d[6]) for d in DIFFERENCES]
    srows += [dict(kind="settled difference, known table", page=d[0], unit=d[1], field=d[2], coder1=d[3], coder2=d[4], settled=d[5], basis=d[6]) for d in KNOWN_DIFFERENCES]
    srows += [dict(kind="reconciler change, coders agreed", page=d[0], unit=d[1], field=d[2], coder1=d[3], coder2=d[4], settled=d[5], basis=d[6]) for d in RECONCILER_CHANGES]
    write("settled.csv", srows, ["kind", "page", "unit", "field", "coder1", "coder2", "settled", "basis"])

    # ledgers
    pc = ["page_ids", "hosts", "addresses", "url_sha256", "publishers", "publisher_sells_ai_or_security", "pub_dates", "read_utc", "status", "body_sha256"]
    la = []
    for u in A_UNITS:
        r = {k: u.get(k, "") for k in ("unit", "label", "pooled", "nested_in", "origin", "origin_desc")}
        r.update(page_cols(u["pages"], man, log))
        for k in ("cost_inference", "cost_servers", "cost_people_time", "cost_other", "income_outside", "income_gift", "income_platform_money",
                  "income_owner_top_up", "income_asset_rise", "running_tokens", "who_paid", "period_cost", "period_income", "wr_cost", "wr_income",
                  "wr_payer", "wr_result", "person_stepped_in", "parts_included", "parts_not_stated", "result_direction", "notes"):
            r[k] = u.get(k, "")
        r["class"] = u["cls"]
        la.append(r)
    fa = ["unit", "label", "pooled", "nested_in", "origin", "origin_desc"] + pc + [
        "cost_inference", "cost_servers", "cost_people_time", "cost_other", "income_outside", "income_gift", "income_platform_money",
        "income_owner_top_up", "income_asset_rise", "running_tokens", "who_paid", "period_cost", "period_income", "wr_cost", "wr_income",
        "wr_payer", "wr_result", "person_stepped_in", "class", "parts_included", "parts_not_stated", "result_direction", "notes", "quotations"]
    write("ledger-a.csv", la, fa)
    lb = []
    for u in B_UNITS:
        r = {k: u.get(k, "") for k in ("unit", "label", "pooled", "origin", "origin_desc")}
        r.update(page_cols(u["pages"], man, log))
        for k in ("cost_inference", "cost_servers", "cost_people_time", "cost_other", "period", "who_bore", "wr_cost", "person_stepped_in", "notes"):
            r[k] = u.get(k, "")
        r.update(u["L"])
        r["income"] = "not stated"
        lb.append(r)
    fb = ["unit", "label", "pooled", "origin", "origin_desc"] + pc + [
        "cost_inference", "cost_servers", "cost_people_time", "cost_other", "income", "period", "who_bore", "wr_cost", "person_stepped_in",
        "L1", "L2", "L3", "L4", "L5a", "L5b", "L6", "notes", "quotations"]
    write("ledger-b.csv", lb, fb)

    # known table
    kr = []
    for cid, desc, how, read in KNOWN_LIST:
        kr.append(dict(row="brief", case=cid, description=desc, known_how=how, this_run=read))
    screened = list(csv.DictReader(open(os.path.join(DATA, "screened.csv"))))
    trace = {"A4": "K14", "B2": "K12", "B6": "K06"}
    for s in screened:
        if s["decision"] == "left out: known case":
            kr.append(dict(row="screened out on title and address", case=trace[s["search"]], arm=s["arm"], search=s["search"], rank=s["rank"],
                           host=s["host"], url_sha256=s["url_sha256"], this_run="not opened"))
    for k in KNOWN_CODED:
        m, meta = man[k["page"]], PAGES[k["page"]]
        lg = log[m["url_sha256"]]
        kr.append(dict(row="opened, coded (enters no count)", case=k["case"], description=k["label"], arm=m["arm"], search=m["search"],
                       rank=m["rank"], host=m["host"], url_sha256=m["url_sha256"],
                       address=m["url"] if meta["addr"] == "keep" else meta["addr"], publisher=meta["publisher"], pub_date=meta["pub_date"],
                       read_utc=lg["read_utc"], status=lg["status"], body_sha256=lg["sha256"], this_run="read (relay)",
                       pooled=k["pooled"], cost=k["cost"], who_paid=k["who_paid"], period=k["period"], whose_record=k["whose_record"],
                       person_stepped_in=k["person_stepped_in"], class_or_links=k["cls_or_links"], notes=k["notes"],
                       quotations=" / ".join('"%s"' % q for q in QUOTES.get(k["page"], [])) if k["page"] == "B-B2-01" and k["pooled"] == "yes" else ""))
    write("known.csv", kr, ["row", "case", "description", "known_how", "arm", "search", "rank", "host", "url_sha256", "address", "publisher",
                            "pub_date", "read_utc", "status", "body_sha256", "this_run", "pooled", "cost", "who_paid", "period", "whose_record",
                            "person_stepped_in", "class_or_links", "notes", "quotations"])

    # fetch log (no addresses)
    outcome = {
        "A-A6-01": "not included: no particular agent or operation (aggregate figures)",
        "A-A3-03": "not included: simulated money",
        "A-A5-05": "not included: product page, no particular agent or operation",
        "B-B2-01": "not included: known case (coded in known.csv)",
        "B-B3-01": "not included: account dated before 1 January 2025 (reproduces B3 rank 2)",
        "B-B3-02": "not included: dated before 1 January 2025",
    }
    by_hash = {m["url_sha256"]: p for p, m in man.items()}
    incl = {p for u in A_UNITS + B_UNITS for p in u["pages"]}
    fl = []
    for d in order:
        p = by_hash.get(d["url_sha256"])
        if d["status"] == "not_opened":
            o = "not opened: " + d["note"]
        elif p in incl:
            o = "included"
        elif p in outcome:
            o = outcome[p]
        elif d["note"].startswith("not text"):
            o = "not included: fetched, but a PDF whose text was not extracted, so unread"
        elif d["status"] in (403, 429):
            o = "not included: wall (HTTP %s), unread; host ended" % d["status"]
        elif d["status"] == 520:
            o = "not included: error (HTTP 520), unread; host ended"
        else:
            o = "not included: error (HTTP %s), unread" % d["status"]
        fl.append(dict(arm=d["arm"], search=d["search"], rank=d["rank"], host=d["host"], url_sha256=d["url_sha256"],
                       read_utc=d.get("read_utc", ""), status=d["status"], bytes=d.get("bytes", ""), body_sha256=d.get("sha256", ""), outcome=o))
    write("fetchlog.csv", fl, ["arm", "search", "rank", "host", "url_sha256", "read_utc", "status", "bytes", "body_sha256", "outcome"])

    # counts for the checkpoint
    for arm in "AB":
        s = [r for r in screened if r["arm"] == arm]
        f = [r for r in fl if r["arm"] == arm]
        opened = [r for r in f if not r["outcome"].startswith("not opened")]
        print(arm, "results", len(s), "kept", sum(r["decision"] == "kept" for r in s), "opened (requests)", len(opened),
              "included pages", sum(r["outcome"] == "included" for r in f), "not opened", len(f) - len(opened))
    print("A units", len(A_UNITS), "origins", len({u["origin"] for u in A_UNITS}),
          "classes", {c: sum(u["cls"] == c for u in A_UNITS) for c in sorted({u["cls"] for u in A_UNITS})})
    print("B units", len(B_UNITS), "origins", len({u["origin"] for u in B_UNITS}))
    for k in ("L1", "L2", "L3", "L4", "L5a", "L5b", "L6"):
        print(" ", k, {m: sum(u["L"][k] == m for u in B_UNITS) for m in ("supported", "claimed", "contradicted", "unknown")})
    for r in arows:
        print("agreement", r["arm"], r["measure"], r["raw_agreement"])


if __name__ == "__main__":
    main()
