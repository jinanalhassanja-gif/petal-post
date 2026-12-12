# Flower Post Office Redesign Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Restyle Petal Post as a "flower post office" without changing any feature.
**Architecture:** One static `index.html`. Replace the page-chrome CSS and markup. Keep the card, seal, envelope and link script, with two small additions (a postmark date and the envelope's postage stamp).
**Tech Stack:** HTML, CSS and vanilla JS. Google Fonts (Archivo, Newsreader and the five card fonts). Playwright for checks.
**Spec:** docs/superpowers/specs/2026-12-12-flower-post-office-redesign-design.md

## Global Constraints
- Colours: #2340A0 airmail blue, #F3F5FA page, #D42A3C stamp red, #F5B8C4 petal pink, #151B3D ink.
- Every element id the script uses keeps its name: tpls r s m o cnt fonts inks cc aligns z flws seals waxes si st sealPrev send2 reset prev cap dname fold send modal mx petals mhead env slot addr seal hint share toast.
- Link encoding is unchanged, so links made before the redesign still open.
- No all-caps labels in the interface (the postmark graphic is the only exception), no accented word in a headline, no soft-shadow card grid.

## Review Focus
- A card link made before the redesign opens the recipient view with the correct names.
- 390px phone width: no horizontal scroll, and the desk sits above the form.
- Dark theme: form text stays readable on the dark page.
- Keyboard: selected tiles are clear without colour, through aria-pressed plus the stamp tick.
- A saved draft from the previous version loads.

---

### Task 1: Restyle the page chrome and the editor form
**Files:** Modify `index.html`. Test `tests/check.py`.
- [ ] Write `tests/check.py` (Playwright): load the page, assert no page errors, every id above exists, clicking a paper tile sets aria-pressed, and the document is no wider than 390px at 390px viewport width.
- [ ] Run it against the new markup (expected to fail until the rewrite lands), then rewrite the head tokens, form CSS and markup.
- [ ] Run `python3 tests/check.py`. Expected: `PASS`.

### Task 2: Desk postmark, airmail stripes, and envelope stamp
**Files:** Modify `index.html`. Extend `tests/check.py`.
- [ ] Add an assertion that `#postmark text` contains today's local year, and that `.pstamp svg` exists after opening the modal.
- [ ] Implement `postmarkDate(): string` (for example "12 DEC 2026", local time). In `setEnv(s)`, render `.pstamp` with `FLM[s.fl].svg`.
- [ ] Add a decode check: the old link prefix `#card-5b226e69676874222c224c696e61` opens with `#mhead` containing "Lina".
- [ ] Run the checks. Expected: `PASS`. Commit, publish the artifact, and push.
