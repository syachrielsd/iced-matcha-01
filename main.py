import os
from pathlib import Path

ENTRY = """Perfect Iced Matcha Latte (1 glass)
4g ceremonial matcha, 60g water at 75°C, 150g cold whole milk, 12g agave syrup, 120g ice.
1. Sift matcha into a bowl, add the water, and whisk fast in an M shape for 30 seconds until smooth and finely frothy.
2. Stir agave into the milk, pour over the ice, then pour the matcha slowly over the top for a green layer. Stir before sipping.
Tip: keep the 1:15 matcha-to-water ratio and never use boiling water — it scorches ceremonial matcha bitter.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
