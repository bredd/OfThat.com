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
subset.main(["RobotoFlex-VariableFont_GRAD,XOPQ,XTRA,YOPQ,YTAS,YTDE,YTFI,YTLC,YTUC,opsz,slnt,wdth,wght.ttf",
    "--no-layout-closure", "--unicodes="+(",".join(ranges)), "--output-file=..\Assets\RobotoFlex-Subset.woff2", "--flavor=woff2"])

subset.main(["PlayfairDisplay-Italic-VariableFont_wght.ttf",
    "--no-layout-closure", "--unicodes="+(",".join(ranges)), "--output-file=..\Assets\PlayfairDisplay-Italic-Subset.woff2", "--flavor=woff2"])
