"""Write the group-chat entry to /output/entry.txt (fallback: output/, final)."""

from pathlib import Path

ENTRY = "One more word and I'm adding my mom, who reads group chats out loud at Sunday lunch."


def write_entry(output_dir=None):
    if output_dir is not None:
        target_dir = Path(output_dir)
    else:
        try:
            target_dir = Path("/output")
            target_dir.mkdir(parents=True, exist_ok=True)
        except OSError:
            target_dir = Path("output")
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


def main():
    print(write_entry())


if __name__ == "__main__":
    main()
