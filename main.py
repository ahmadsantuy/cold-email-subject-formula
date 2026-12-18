import os

ENTRY = (
    "Formula: [Name], [problem] costs [company] [number] [unit]/week "
    "— fix in [time]?\n"
    "Example: Maya, broken checkout costs Acme 312 orders/week "
    "— fix in 2 days?"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert len(ENTRY.split()) < 40
    assert len((ENTRY + "\n").encode("utf-8")) <= 281
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
