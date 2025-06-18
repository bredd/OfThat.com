# Prep Fonts

## Introduction
I have chosen to use Roboto-Flex for my main text font in the blog. It's a great font, open licensed, and as a Variable font, you can use one font source to get all different weights and use the custom `axes` to generate unique variations. It includes glyphs for ASCII, Latin-based text (European), and also Cyrillic, Vietnamese and others.

The downside of Roboto-Flex is that it's a big download for a web font. The full copy in `.ttf` format is 1.6MB. In `.woff2` format it's still 731KB. This is due to a couple of factors, the number of glyphs (to support all the languages) and the extra information needed to make a variable font. Thus, the goal to create a subset of the full font.

One option is just to use Google Fonts. They are convenient, reliable, and distributed over Google's CDN. All you have to do is put the following at the beginning of your `.CSS` file:

```
@import url('https://fonts.googleapis.com/css2?family=Roboto+Flex:opsz,wght@8..144,100..1000&display=swap');
```

Google takes care of the rest. Determining, based on the browser, how the .css should be encoded and setting up multiple subsets for Cyrillic, greek, Vietnamese, and Latin charsets. Browsers will just download what they need.

The downside of this is that it discloses to Google who is browsing to your site. It violates my privacy principles. Because Roboto-Flex is under open license, I could just download the subsets that Google uses and set them up myself. However, the number of subsets they have and browser compatibility issues makes that inconvenient. (See [https://24ways.org/2011/creating-custom-font-stacks-with-unicode-range](https://24ways.org/2011/creating-custom-font-stacks-with-unicode-range)).

So, the best option is to build my own subset of Roboto-Flex. After trying and failing with several online tools I learned that the fontTools library for Python does everything I need and quite conveniently. Thus, `reduce_Roboto.py` script in this folder.

The resulting font is `RobotoFlex-Subset.woff2` which is still a roughly 370K download. I could make it smaller by removing the Latin-1 charset that supports Western European languages (since I'm writing in English) but 370K is tolerable especially when you consider that, as a variable font, I'm able to derive the whole font family from one download; Regular, Bold, Light, Italic, etc.

## Italics

Italics can be synthesized from Roboto Flex but they use the standard form. So, instead, I use 

## Installation

[FontTools package is here](https://pypi.org/project/fonttools/) [FontTools Documentation is Here](https://fonttools.readthedocs.io/)

Of course, you first need Python to be installed. It often comes with the baseline FontTools. But, in order to compress into woff2 format there are some optional parts. After installing python, execute the following shell command:

```sh
pip install fonttools[woff]
```

## Scripts

This folder contains the following Python scripts:

* enum_Roboto.py: Enumerates the contents of the RobotoFlex.ttf font
* reduce_Roboto.py: Extracts a subset of RobotoFlex and saves it in compressed form to RobotoFlex-Subset.woff2

## Using the font

As a variable font, we can generate an entire family from just one download. But doing so still requires multiple @font-face declarations. Much of the following comes from [this article](https://fonts.google.com/knowledge/using_type/loading_variable_fonts_on_the_web) and from having Google fonts generate templates using a URL like this [](), and from here [https://fonts.google.com/selection/embed](https://fonts.google.com/selection/embed) and here [https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_fonts/Variable_fonts_guide](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_fonts/Variable_fonts_guide)

## What's in Roboto

Enumerating Roboto gave me these ranges:
ASCII
U+0000-U+0000   Null
U+000D-U+000D   Carriage return (not sure why there's a glyph)
U+0020-U+007E   ASCII
Latin Extended A
U+00A0-U+017E   Latin Extended A
Latin Extended B
U+018F-U+018F   Latin capital letter schwa
U+0192-U+0192   Latin small letter f with hook
U+01A0-U+01A1   Latin capital and small letter O with horn
U+01AF-U+01B0   Latin capital and small letter U with horn
U+01C4-U+01CC   Latin digraphs for serbian
U+01E6-U+01E7   Latin capital and small letter G with caron
U+01EA-U+01EB   Latin capital and small letter O with ogonek
U+01FA-U+021B   Latin letters with unusual accents
U+022A-U+022D   Latin letter O with various markings
U+0230-U+0233   Latin letters with unusual accents
IPA Extensions
U+0259-U+0259   Latin small letter schwa
Modifiers
U+02B9-U+02BC   Phonetic Modifiers
U+02C6-U+02C7   More modifiers
U+02C9-U+02C9   Modifier Macron
U+02D8-U+02DD   Spacing clones of diacritics
Combining Diacritical Marks
U+0300-U+0304   Ordinary Diacritics
U+0306-U+030C   Combining Diacritics
U+030F-U+030F   Combining Double Grave
U+0311-U+0311   Combining Inverted Breve
U+031B-U+031B   Combining Horn
U+0323-U+0324   Combining Dot and Diareses
U+0326-U+0328   Combining Stuff
U+032E-U+032E   Combining Breve Below
U+0331-U+0331   Combining Macron Below
Greek
U+0374-U+0375   Greek Numeral Signs
U+037E-U+037E   Greek Punctuation
U+0384-U+038A   Greek Letters
U+038C-U+038C   Greek O with Tonos
U+038E-U+03A1   Greek Capital Letters
U+03A3-U+03CF   Greek Letters
U+03D7-U+03D7   Greek Kai
Cyrillic
U+0401-U+044F
U+0451-U+045F
U+0490-U+0493
U+0496-U+049D
U+04A0-U+04A3
U+04AA-U+04B3
U+04B6-U+04BB
U+04C0-U+04C2
U+04CF-U+04D3
U+04D6-U+04D9
U+04DC-U+04DD
U+04E6-U+04E9
U+04EE-U+04F3
U+04FE-U+04FF
Latin Extended Additional
U+1E80-U+1E85   Latin W with accents
U+1E9E-U+1E9E   German Esset
U+1EA0-U+1EF9   Latin letters with various accents
General Punctuation
U+2002-U+2002   En Space
U+2009-U+2009   Thin Space
U+200B-U+200B   Zero Width Space
U+2010-U+2010   Hyphen
U+2013-U+2015   Dashes: en em bar
U+2018-U+201A   Half quotes (left and right)
U+201C-U+201E   Full quotes (left and right)
U+2020-U+2022   Daggers and Bullets
U+2026-U+2026   Ellipses
U+2030-U+2030   Per Mille Sign
U+2032-U+2033   Prime and Double Prime
U+2039-U+203A   Angle Quotes
U+2044-U+2044   Fraction Slash
U+2052-U+2052   Commercial Minus
Subscripts and Superscripts
U+2074-U+2074   Superscript 4 (why this and not others?)
Currency Symbols
U+20A1-U+20A1   Colon Sign
U+20A3-U+20A4   Franc and Lira
U+20A6-U+20A7   Naira and Peseta
U+20A9-U+20A9   Won
U+20AB-U+20AD   Dong Euro and Kip
U+20B1-U+20B2   Peso and Guarani
U+20B4-U+20B5   Hryvnia and Cedi
U+20B8-U+20BA   Tenge Rupee Lira 
U+20BC-U+20BD   Manat Ruble
Letterlike Symbols
U+2116-U+2116   Numero Sign
U+2122-U+2122   Trademark Sign
U+2126-U+2126   Ohm Sign
Arrows
U+2190-U+2193   Left, Up, Right, Down Arrows
Mathematical Operators
U+2206-U+2206   Delta / Increment
U+2212-U+2212   Minus
U+2215-U+2215   Division Slash
U+2219-U+2219   Bullet Operator
U+2248-U+2248   Almost Equal
U+2260-U+2260   Not Equal
U+2264-U+2265   Less or equal / Greater or equal
Miscellaneous Mathematical Symbols-A
U+27E8-U+27E9   Left and right angle brackets
Private Use Area
U+F50E-U+F511
U+F518-U+F51B
U+F522-U+F525
U+F528-U+F529
U+F52C-U+F52D
Alphabetic Presentation Forms
U+FB00-U+FB04   ff fi fl ffi and ffl ligatures
Arabic
U+FEFF-U+FEFF   Zero-width no break space.
U+FFFD-U+FFFD   Replacement Character
