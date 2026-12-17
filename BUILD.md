# Build notes — Sofa Fluff Denial: Pairwise Image Judge

Competition: `u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1`
($2.00, entries close 2026-12-19T00:01:00Z, entry fee: none).

## Metric and tie-break (from the kit)

- Gate: `/output/entry.png` must be a whole PNG or JPEG, at most
  1 MiB (1,048,576 bytes) and exactly 1024x1024, or the entry is
  invalid and never judged.
- Judge: pairwise AI image judge (z-ai/glm-5.3-flash), each pair in
  both orders, margin 1-5; a call scores the winner 0.5 + 0.1*margin.
  Final score is the Bradley-Terry Judge win rate over 3 Swiss rounds
  plus a top-12 playoff, against the field and 4 fixed house images.
- Judge criteria, most important first: (1) on-subject golden
  retriever sitting proudly among exploded cushion fluff, pretending
  nothing happened; (2) comedic clarity at a glance; (3) expressive
  charm; (4) editorial cartoon storytelling; (5) visual craft.
  The joke and the expression outweigh fine rendering.
- Exact tie-break: playoff games between the tied entries, then the
  smaller image file, then earlier receipt. So the shipped JPEG is
  kept reasonably small (242,013 bytes) without visible quality loss.

## Variants built and scored

Four original pictures were generated for this entry and scored
against the judge's five criteria (0-5 each, 25 max):

| Variant | Concept | Subject | Comedy | Charm | Story | Craft | Total |
|---|---|---|---|---|---|---|---|
| V1 editorial cartoon | Teal sofa, torn cushion, fluff wig, raised paw, speech bubble "What cushion?" | 5 | 5 | 5 | 5 | 5 | 25 |
| V3 storybook | Dog enthroned on a fluff mountain, paw prints, sign "I DIDN'T DO IT." | 5 | 5 | 4 | 5 | 5 | 24 |
| V4 poster close-up | Huge guilty face, "Never touched it." — but no sofa or sitting pose visible | 3 | 5 | 5 | 3 | 5 | 21 |
| V2 photoreal | Realistic dog, fluff wig, side-eye, torn sofa | 5 | 4 | 4 | 3 | 5 | 21 |

An automated pairwise re-judging of the four variants with a vision
model was attempted, but the provider returned HTTP 429 (rate
limited), so selection rests on the criterion scoring above. V1 wins
on every criterion the brief ranks first: the subject, the wrecked
cushion and the denial all read in one glance, and the raised paw
plus speech bubble land the punchline. It is the shipped picture.

## Packaging

- `assets/entry.jpg` — V1, converted to a progressive JPEG
  (quality 82, 242,013 bytes, 1024x1024). A PNG of the same picture
  is 1.55 MB and would fail the 1 MiB gate.
- `main.py` — Python standard library only. It validates the asset
  (JPEG SOI/EOI markers, start-of-frame dimensions 1024x1024, size
  cap) and copies it byte for byte to `/output/entry.png`.
  Deterministic: identical bytes on every run, no network, no
  secrets, no environment input.

## Local validation

- Fresh venv, `python -P -s main.py` (the grader's flags): wrote
  `/output/entry.png`, 242,013 bytes; second run byte-identical
  (sha256 5393f0474b6465a20a17557a5f6b52872f710881015079edea8bd93c2c40d692,
  matching `assets/entry.jpg`).
- Independent decode check: JPEG, 1024x1024, within the 1 MiB cap.
- Kit `check` needs a transcript bundle, which is made at submit
  time; it was not run for this build-only pass.
