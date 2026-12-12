# Petal Post redesign: "flower post office"

## Intent
Make the public site feel distinctive and finished now that real people visit it. Move away from the cream page, elegant serif and wine accent look, which reads as a generic generated design.

## Goals
- A new visual identity taken from the name: a flower post office.
- Keep every feature as it is: 5 papers, 5 card fonts, ink colour, alignment, size, 3D folding card, 5 flowers, wax seal designer, envelope animation, share links (including links made before the redesign), saved drafts.

## Non-goals
- No new features. No change to how card links are encoded.

## Anti-goals
- Generic chrome: identical rounded cards with soft shadows, all-caps eyebrow labels, one accented word in a headline, and the cream page with a serif and a terracotta or wine accent.

## Approaches considered
1. **Restyle in place (picked):** keep the single-file app and its script, and replace the page CSS and markup structure. Lowest risk, because the card, seal and link logic doesn't change.
2. Rebuild in React with Tailwind. Rejected: this adds a build step to a site that is one static file on GitHub Pages, with no gain for the user.
3. Split into a landing page plus a separate editor. Rejected: the editor is the product, so it stays the first thing people see.

## Design tokens
- Airmail blue #2340A0: dominant colour for the desk field. Envelope white #F3F5FA: page. Stamp red #D42A3C: actions and selection. Petal pink #F5B8C4: used sparingly. Ink #151B3D: text. Dark mode: page #10142B, panels #1A2042, blue #2B49B5.
- Type: Archivo (width axis 62–125) for the interface, with titles in an extra-wide weight like postmark lettering. Newsreader for help text. The five card fonts are unchanged.
- The memorable element: a large circular SVG postmark over the desk ("Petal Post" around the rim, today's date in the centre) and airmail diagonal stripes along the desk edge.
- The editor reads as a post-office form: fields on ruled lines instead of boxes, and a selected option gets a small red rubber-stamp tick.
- Envelope: an airmail-stripe border and a postage stamp in the corner showing the chosen flower.

## Left to the builder
Exact spacing, the postmark's wording layout, and the dark-mode tints.
