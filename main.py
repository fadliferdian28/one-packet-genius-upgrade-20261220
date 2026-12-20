"""Write the one-sentence instant-noodle upgrade to entry.txt."""

import os

# One upgrade only: miso butter, melted into the hot broth.
ENTRY = (
    "Mash a knob of butter with white miso and melt it into the steaming "
    "broth, turning every strand glossy, caramel-salty and deeply savoury "
    "like ramen-shop soup."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
