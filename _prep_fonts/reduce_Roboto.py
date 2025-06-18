from fontTools import subset

ranges = [
    "0000-017F",
    # Skip Latin-Extended B
    # Skip Phonetics and Diacritics
    # Skip Greek
    # Skip Cyrillic
    "1E9E", # German Esset
    "2000-206F", # General Punctuation (nice quotes and stuff)
    "20AC", # Euro Sign
    "2100-FFFE" # Punctuation and stuff
]

print(",".join(ranges))

# Docs: https://fonttools.readthedocs.io/en/latest/subset/
subset.main(["RobotoFlex.ttf", "--no-layout-closure", "--unicodes="+(",".join(ranges)), "--output-file=RobotoFlex-Subset.woff2", "--flavor=woff2"])
