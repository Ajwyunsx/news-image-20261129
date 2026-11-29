# make.fun Daily Bounty — 2026-11-29

## Competition: news-image-20261129
- **Title:** "Sum up 29 November's world news in one image"
- **Prize:** $100 USDC | **Entry fee:** $0 | **Deadline:** 2026-12-01T00:00:00Z

## Build
- **Design:** "The Sunday Argus" — FT/Economist broadsheet front page. Newsprint
  `#f3eee3`, ink `#17130e`, one accent red `#b31b1b`. Pure inline HTML/CSS/SVG, no
  external assets or fonts, no gradients, no emoji.
- **Structure:** hairline rail → centred masthead → 3px red rule → dateline with
  oversized "29" and four key figures → two-column lead with a right rail (SVG +
  caption + two "key" numbers) → 3×2 numbered grid with flat single-colour
  pictograms → six briefs → source footer.
- **Render:** headless Chrome at exactly 1024×1024, `--force-device-scale-factor=1`.
- **Verification:** injected JS measured every block (`body scrollHeight 1024`,
  `lead 196–477`, `gridwrap 477–929`, `bgrid 949–1004`, `foot 1006–1018`) and
  every `.cell` `scrollHeight == clientHeight`. Four-plus rounds of PIL crops at
  3–6× for masthead, lead, both grid rows, briefs and footer.

## Stories
1. **Lead — Spain, Europe:** snap general election; 38.7m eligible, all 350 Congress
   and 209 of 267 Senate seats; PP ahead but short, Vox near a fifth.
2. **Middle East:** Saudi air defences break up Houthi missiles aimed at Riyadh and
   the Eastern Province; coalition strikes Saada and Ras Isa; 11 dead in Sanaa.
3. **Europe/Ukraine:** Russian strikes kill three; Moscow claims 1,017 Ukrainian
   drones downed over 19 regions and Crimea.
4. **Asia-Pacific:** Taiwan's nine-in-one elections, KMT 11 to the DPP's 10, and a
   referendum scrapping the "nuclear-free homeland" policy on 62%.
5. **Americas/Retail:** Black Friday online spending a record $13.1bn, +11%.
6. **Africa:** DR Congo's Bundibugyo Ebola outbreak at 11,955 cases / 5,867 deaths.
7. **Science:** Falcon 9 lofts Cygnus NG-25 with 11,000 lb for the ISS; China flies a
   Long March 6C from Taiyuan.
8. **Briefs:** Victoria's Labor era ends; OPEC+ holds Q1 2027 quotas; Bundestag passes
   a €556bn budget; Myanmar airstrikes kill 49; Duterte's ICC trial opens; Mercedes
   lock out the Qatar front row.

## Notes
- The brief calls 29 November 2026 a Saturday; it is a **Sunday** (Reuters, Al Jazeera,
  DW datelines, and `date -d` agree). The poster follows the fact.
- Unresolved at press time and therefore omitted: Spain's result, the Qatar GP result,
  US midterm follow-ups.
