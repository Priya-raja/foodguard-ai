"""Keep static demo catalog synchronized without Azure configuration."""

from pathlib import Path
import shutil

root = Path(__file__).resolve().parent.parent
shutil.copyfile(root / "data/food_products.json", root / "frontend/src/data/products.json")
print("Synthetic demo catalog synchronized.")
