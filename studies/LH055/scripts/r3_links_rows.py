#!/usr/bin/env python3
"""LH055 round 3: writes links_r3.csv (link codings for Check Point, S05, first read 18 November 2026, and
the three intake documents S15 to S17), by campaign as well as by link, under the rule of record Method 5.

Usage (from the repository root): python3 -I studies/LH055/scripts/r3_links_rows.py
links.csv (round 1) and links_r2.csv (round 2) are left unchanged; round 1's S05 rows ('unknown, not read')
are superseded for S05 by the rows here. Links L3 to L6 are coded for acquired credentials, as before.
Version 0.8: S16 L1 recoded claimed (R-0209 M5).
"""
import csv, os

STUDY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINKS = {"L1": "credential acquisition", "L2": "demonstrated credential validity or access",
         "L3": "integration into an inference gateway", "L4": "actual inference consumption",
         "L5": "further hunting enabled by that consumption", "L6": "acquisition of additional usable resources"}
S = "supported by the stated evidence"
C = "claimed without sufficient disclosed support"
U = "unknown"
NO = "no: a different campaign; cannot confirm or contradict Campaign 1"
NX = "no: not ARTEX; a mechanism case like SANS's, from incident response"
NF = "no: a framework overview and other campaigns; cannot confirm or contradict Campaign 1"
CP = "Check Point's ten exposed console databases (certificate, crypto-draining and gaming-account campaigns among them)"
GL = "Mandiant's LLMJacking incident response and GTIG's LLM Mixer analysis (not ARTEX)"
MS = "Microsoft's ARTEX overview of 25 November (Storm-0940 and other named actors)"
WZ = "Wiz's ARTEX-using actor against IT and software vendors (October 2026; overlaps Storm-0940, by Wiz's account)"
ROWS = [
 ("S05", CP, NO, "L1", U, "Describes credentials of other kinds acquired and checked (signing certificates, game-account credentials, cloud storage keys in one case) but no AI credentials; its article text never says 'API key', and 'stolen' occurs once, in an agent's quoted reasoning about a crypto receiving address (scripts/r3_tables.py). Silence is not a negative.", "LH055-C173; LH055-C177; LH055-C179"),
 ("S05", CP, NO, "L2", U, "No AI credential validated; the validation pipelines it describes are for certificates and game accounts.", "LH055-C173; LH055-C179"),
 ("S05", CP, NO, "L3", U, "One console reached its model 'behind a third-party relay'; who runs the relay and whose keys or capacity it served are not stated.", "LH055-C178"),
 ("S05", CP, NO, "L4", U, "Token counts read from console databases show inference consumed, but nothing ties it to acquired credentials; costs are Check Point's estimates at official prices, with no payer stated.", "LH055-C171; LH055-C172; LH055-C178"),
 ("S05", CP, NO, "L5", U, "Not addressed: no source of inference is given, so no link from acquired credentials to further hunting can be read.", ""),
 ("S05", CP, NO, "L6", U, "Not addressed for AI resources.", ""),
 ("S15", GL, NX, "L1", S, "Mandiant's incident response describes actors compromising cloud environments and using legitimate credentials, potentially sold or leaked, to reach model services.", "LH055-C182; LH055-C184"),
 ("S15", GL, NX, "L2", S, "In one investigation the shared credentials gave access to model services, and a botnet or proxy service used them for millions of calls before revocation.", "LH055-C184"),
 ("S15", GL, NX, "L3", S, "Mandiant's table of observed tactics says actors deployed open-source API gateways and custom relays in compromised environments to sell access; a one-line summary pooling intrusions, and a gateway for resale rather than for the actor's own hunting.", "LH055-C186"),
 ("S15", GL, NX, "L4", S, "Billing and call volumes from incident response: single-day charges over $100,000, cumulative abuse up to $1 million, millions of calls in about 24 hours.", "LH055-C183; LH055-C184"),
 ("S15", GL, NX, "L5", C, "One sentence in a table of observed tactics says an actor ran agentic frameworks on compromised GPU instances to automate further exploitation of the compromised network. Stated as observed, but pooled across intrusions with no case described, the acquired resource is compute rather than a key, and 'further exploitation' is wider than further credential hunting; so claimed, and the coding is weak either way.", "LH055-C185"),
 ("S15", GL, NX, "L6", U, "Resale of access to stolen resources is monetisation; no further usable resources are said to come back from the consumption.", "LH055-C186; LH055-C187"),
 ("S16", MS, NF, "L1", C, "One guidance line asserts that AI agents have focused on credentials for AI services, with no case, count or evidence in the document, most likely restating S08's GitHub hunting for AI inference keys, and not said to be ARTEX's agents; the credentials it describes for Storm-0940 are application credentials the actor supplied or stole, used against Microsoft 365, and its one AI-agent secret-hunting case links to the 5 November report (S08). So claimed without sufficient disclosed support, by the origin publisher's restatement (recoded from unknown in version 0.8, notes/R-0209-lh055-r3-evidence.md M5).", "LH055-C198; LH055-C202; LH055-C212"),
 ("S16", MS, NF, "L2", U, "Not addressed for AI credentials.", ""),
 ("S16", MS, NF, "L3", U, "Describes an optional ARTEX pool function that switches models or keys when one fails: a design feature, as Datadog describes, showing no acquired key loaded into it.", "LH055-C194; LH055-C195"),
 ("S16", MS, NF, "L4", U, "AI compute hijacking appears only in defensive guidance and alert lists, with no observed case; the 5 November report's 'abuse of Azure AI services' is neither restated nor withdrawn.", "LH055-C200; LH055-C201"),
 ("S16", MS, NF, "L5", U, "Not addressed.", ""),
 ("S16", MS, NF, "L6", U, "Not addressed.", ""),
 ("S17", WZ, NO, "L1", U, "Describes identity attacks on software vendors and relays Microsoft's stolen vendor credentials; nothing on AI credentials, models or inference (scripts/r3_tables.py).", "LH055-C204; LH055-C205"),
 ("S17", WZ, NO, "L2", U, "Not addressed for AI credentials; most attempts failed.", "LH055-C209"),
 ("S17", WZ, NO, "L3", U, "Not addressed.", ""),
 ("S17", WZ, NO, "L4", U, "Not addressed.", ""),
 ("S17", WZ, NO, "L5", U, "Not addressed.", ""),
 ("S17", WZ, NO, "L6", U, "Not addressed.", ""),
]


def main():
    p = os.path.join(STUDY, "links_r3.csv")
    w = csv.writer(open(p, "w", newline=""), lineterminator="\n")
    w.writerow(["source_id", "campaign", "bears_on_amazon_campaign1", "link_id", "link", "status", "reason", "claim_ids"])
    for s, camp, bear, lid, st, reason, ids in ROWS:
        w.writerow([s, camp, bear, lid, LINKS[lid], st, reason, ids])
    print(len(ROWS), "rows written to links_r3.csv")


if __name__ == "__main__":
    main()
