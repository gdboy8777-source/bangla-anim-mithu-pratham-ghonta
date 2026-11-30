# Playbook 50 — Story Facts, Calendar, Weather, Numbers & Prop Continuity

## Purpose
Prevent visual props and environments from contradicting explicit story facts: wrong month/season, receipt item/value, watch time, fish species, quantity, dates, age, money, medicine or object state.

## Canonical fact ledger
Create a structured fact ledger from approved source material before prop design. Each fact includes: `factId`, exact source reference (`utteranceId`/screenplay line), fact type, authoritative value, units/currency/locale, valid time interval, affected locations/shots, visual representation, allowed variants, evidence frame and status.

Fact types include but are not limited to: date/month/year, local calendar month, season, weather, time of day/clock time, age, number/count, money/currency, measurements, object type/species, material, ownership, costume, health/physical state and location.

## Prop text and numeric accuracy
- Every visible receipt, letter, calendar, watch, price label, medication label, sign, clock, ledger or written document that communicates story facts must be generated from the fact ledger, not retyped manually in a component.
- Exact nouns and quantities matter. Do not substitute a ring for an earring, one fish species for another, 1,200 for 2,400, or a blank plate for a specified meal.
- Numbers and date formats must follow the approved script and cultural context. If typography limits legibility, simplify layout without changing the fact.
- Props must show state transitions when narrated: page flip, mark/cross, door latch, object pickup, empty/filled medicine container, steaming/cooling food, wet/dry clothing.

## Calendar, season and weather continuity
- Keep Gregorian and local-calendar facts in one linked record where both are shown. Every calendar page has a valid start/end date and transition event.
- Weather, light, vegetation and clothing must agree with the date/season/time/location facts. Do not show a winter month on a calendar throughout monsoon scenes unless the story explains the contrast (e.g. a stale calendar as a clue).
- A page flip or time jump must visibly and logically update the calendar. Do not pre-show a later month before the narration introduces it unless it is a deliberate reveal.
- Clock hands must match the stated time. Use a single calculation helper and tests rather than manually placing hands.

## Acceptance tests
- Validate required facts have one or more assigned shots and rendered evidence.
- Compare all visible text/numbers against the ledger with a text extraction or visual review as appropriate. OCR may assist but human visual verification is required for complex Bangla typography.
- Review continuity across adjacent shots and across season/time jumps.
- Any contradiction to an explicit approved story fact is P1 and blocks release until corrected or resolved with the user.
