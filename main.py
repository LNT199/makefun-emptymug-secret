"""Print one short text from an empty desk mug.
The text is at most 160 characters."""
entry = "Priya, it's 3 PM. Your calendar says 'deep work' till 4. I've watched you shop for socks for 40 minutes. Refill me, and I'll keep your secret."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
