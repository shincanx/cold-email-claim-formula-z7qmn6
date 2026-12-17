import os

ENTRY = (
    'Formula: "[claim from their site]" — but [asset] stalled [actual time] at [step]\n'
    'Example: "live in five minutes" — but onboarding stalled 40 minutes at step 3'
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
