import os
from pathlib import Path

ENTRY = """Company: FormField checks online forms field by field, returning a plain-English fix list. For small shops losing signups. $9 per form, first field free.
First page, as the Visitor read it: "FormField. We make forms better. Trusted by growing teams. Get started today."
Visitor, 54/100: "Better how, for whom, at what price? And where is one piece of work I can check?"
Fixed page: "Your signup form loses people at one field. FormField finds it: within a day, every field judged — what it asks, where people quit, exact replacement words. $9 per form, first field free. Sample: 'Phone (required)' becomes 'Mobile, only for delivery updates'; quitting there fell by a third in our test shop. No account, no call: paste, read, decide."
First job: "Judge five fields of a bakery pre-order form, one fix each, in ten minutes."
Visitor, 87/100: "What, for whom, how much, and proof I could read. I am staying. Open it."
Note: the sample result is labelled a test shop, not a customer claim."""


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # Create the directory on demand so a fresh /output works as-is.
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
