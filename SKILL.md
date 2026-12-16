---
name: kinshu-open-house-packet
description: "Build an open-house event brief from approved facts. Use when preparing a registration page, event email, agent checklist, or real-estate open-house post."
---

# Open House Packet

1. Confirm the event name, address, local start and end, IANA timezone, and what the organizer has approved for public use.
2. Build input using example.json. Run `python3 scripts/run.py input.json` from the skill folder where code execution is available.
3. Draft the requested announcement from public_brief. Include the local date and timezone. Keep needs_confirmation separate and never infer access, parking, or accommodations.
4. Confirm the copy with the organizer before any publication. If inputs are inconsistent, report which facts need correction and keep the draft pending.
