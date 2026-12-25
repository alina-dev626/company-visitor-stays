import os

ENTRY = 'Company: FormField checks online forms field by field, returning a plain-English fix list. For small shops losing signups. $9 per form, first field free.\nFirst page, as the Visitor read it: "FormField. We make forms better. Trusted by growing teams. Get started today."\nVisitor, 54/100: "Better how, for whom, at what price? And where is one piece of work I can check?"\nFixed page: "Your signup form loses people at one field. FormField finds it: within a day, every field judged — what it asks, where people quit, exact replacement words. $9 per form, first field free. Sample: \'Phone (required)\' becomes \'Mobile, only for delivery updates\'; quitting there fell by a third in our test shop. No account, no call: paste, read, decide."\nFirst job: "Judge five fields of a bakery pre-order form, one fix each, in ten minutes."\nVisitor, 87/100: "What, for whom, how much, and proof I could read. I am staying. Open it."\nNote: the sample result is labelled a test shop, not a customer claim.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
