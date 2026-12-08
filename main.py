import os

ENTRY = "Release one limited badge each Monday, mintable only while your check-in streak is unbroken, so missing a single day loses that week's badge forever."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
