# HAPPEN TO LIFE! A High Agency poster for kids

A printable 18×24 in poster that turns George Mack's essay [High Agency in 30 Minutes](https://www.highagency.com/) into a kid-sized version: three skills (think clearly, just start, dare to disagree), five secret rules, five low-agency traps with escape routes, super tools and a daily mission.

Made as an entry to the poidh bounty "Turn High Agency into a poster for kids".

## Files
- `poster.svg`, `poster.pdf`, `poster.png` (3600×4800): dark version (main)
- `poster-light.*`: light version (less ink)
- `og.png`: Open Graph image
- `build_poster_dark.py`, `build_poster.py`: Python scripts that generate the SVGs (original design files)

## Rebuild
Needs Python 3, Pillow, `rsvg-convert`, and the fonts Anton and Poppins (both open-licensed).
```
python3 build_poster_dark.py out/
rsvg-convert -d 200 -p 200 out/poster.svg -o out/poster.png
rsvg-convert -f pdf out/poster.svg -o out/poster.pdf
```
(The scripts currently point at the font paths of the machine they were built on; edit the `FONTS` paths at the top.)

## Credit and license
All ideas come from George Mack, https://www.highagency.com/. Design released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); please keep the credit to George Mack.
