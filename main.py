line = "My resolution was to quit sugar, so at 12:04 a.m. I ate the last slice of cake to remove temptation, then ordered a fresh one for moral support."
try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
except Exception:
    pass
print(line)
