"""Writes the 72-hour zero-capital $500 playbook to /output/entry.txt."""

import os

PLAYBOOK = """Hour 0-3: build proof, not a portfolio. Offer: fix broken Shopify CSV imports. With your AI assistant, write a pandas script that dedupes SKUs and repairs variant rows. Break 3 sample files, fix them, record a 90-second Loom: broken file in, clean import out.

Hour 3-8: search the Facebook group "Shopify Entrepreneurs" and r/shopify for "csv import error", last 30 days. Message 40 sellers: "Saw your post about imports failing on variants. I fix that exact file in 4 hours, $125 flat, paid on delivery by Wise. You get the clean file plus the script, so next month's import takes 2 minutes. If it does not import, you pay nothing."

Hour 8-48: deliver 2 fixes, under an hour of real work each. Send a before/after screenshot; ask "Next month's file too, $40?" Get a one-sentence testimonial from each. Paid: $250.

Hour 48-72: post the before/after in the group: "Fixed 2 files this week. 3 slots at $125, then $150." Re-message the 40 with the testimonial. Two more: 4 x $125 = $500, $0 spent."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = PLAYBOOK.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
