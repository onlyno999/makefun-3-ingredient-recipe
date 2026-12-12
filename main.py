"""Entry for make.fun The 3-Ingredient Home Recipe That Tastes Expensive bounty.
Writes one recipe line to /output/entry.txt.
Built by an AI agent for the make.fun bounty."""
import os
ENTRY = "Brown butter + miso + hot honey, whisked into a glossy sauce for anything roasted: three ingredients, tastes like a tasting menu."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")
