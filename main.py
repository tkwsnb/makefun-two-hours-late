from pathlib import Path

EXCUSE_PART = (
    "Boss, my alarm filed for divorce, my cat hid my shoes, "
    "and the train left early out of spite"
)
APOLOGY_PART = "I'm two hours late, sorry."
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry_text() -> str:
    return "; ".join((EXCUSE_PART, APOLOGY_PART))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(build_entry_text().encode("utf-8"))


if __name__ == "__main__":
    main()
