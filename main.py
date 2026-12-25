import os

PITCH = """Dead Link Insurance. A nightly audit that finds broken checkout, pricing and signup links on small Shopify stores and files a fix report before customers hit them
Price: $19/month per store
The Investor, 63 out of 100 so far: When one of your ten free stores gets a catch, what exactly does the seller see, and how fast does it reach them?
I answered: Within 15 minutes of the nightly crawl, the seller gets one email and a phone alert: a screenshot of the broken buy button, the exact page URL, when it broke, how many product views hit it since, and the one-line fix (usually re-enable the app embed). No dashboard to check. First catch is free and timestamped, so the $19 decision is: pay, or go back to finding out from angry customers.
The Investor, 86 out of 100: You counted the hours between a broken button and an angry email, and that is the product.
"""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
