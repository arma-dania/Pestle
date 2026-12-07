# Malebog – Tyve elskede bibelvers (Bibelen 1992)

`malebog.pdf` er en A4-malebog med forside, tyve malesider og en indholds-/kildeside.
Bibelteksterne er gengivet efter Bibelen, den autoriserede danske oversættelse 1992
(© Det Danske Bibelselskab) og kontrolleret mod bibelselskabet.dk.

Genbyg: `python3 build.py && node topdf.js` (kræver fonttools og Playwright/Chromium).

## Drengeudgave med maskiner

`malebog-maskiner.pdf` har de samme 20 vers og naturtegninger, men med traktorer, vogne,
rendegravere, gravkøer, dumpere, bulldozere og gummigeder sat ind i landskabet (`machines.py`).
Genbyg: `python3 boys.py && node topdf.js malebog-maskiner.html malebog-maskiner.pdf`.
