# Daily WhatsApp Deals & Trends Summary Report

Static public page for Amol's daily deals report (morning and evening editions).

- `index.html` — the published page. Update this same file for each edition so the public link stays the same.
- `report.md` — the current edition source (Midday, 27 Dec 2026).
- `enhance_page.py` — adds the edition note, footer and mobile table styling after conversion.

Rebuild after replacing `report.md`:

    tail -n +2 report.md | pandoc -s --toc --toc-depth=2 --metadata title="Daily WhatsApp Deals and Trends Summary Report - Midday, 27 Dec 2026" -o index.html
    python3 enhance_page.py

Update the title/date in the pandoc metadata and re-check that seller phone numbers are omitted before publishing.
