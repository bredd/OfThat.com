# Enumerate the characters in the Roboto-Flex font

from fontTools.ttLib import TTFont
font = TTFont('RobotoFlex.ttf')
cmap = font['cmap'].getBestCmap()
last = -2
start = -2
for codePoint, glyphName in cmap.items():
    if codePoint != last+1:
        if start >= 0:
            print(f"U+{start:04X}-U+{last:04X}")
        start = codePoint
    last = codePoint
print(f"U+{start:04X}-U+{last:04X}")