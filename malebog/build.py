"""Bygger malebogen: python3 build.py && node topdf.js"""
import pages2 as P
import pages3 as Q
from render import html_doc

VERSES = [
    (P.page_sl23,   "Salme 23,1-2",          "Herren er min hyrde, jeg lider ingen nød …"),
    (P.page_sl121,  "Salme 121,1-2",         "Jeg løfter mine øjne mod bjergene …"),
    (P.page_es40,   "Esajas 40,31",          "Men de, der håber på Herren, får nye kræfter …"),
    (P.page_matt6,  "Matthæus 6,28-29",      "Læg mærke til, hvordan markens liljer gror …"),
    (P.page_klag3,  "Klagesangene 3,22-23",  "Herrens troskab er ikke hørt op …"),
    (P.page_joh3,   "Johannes 3,16",         "For således elskede Gud verden …"),
    (P.page_fil4,   "Filipperbrevet 4,4",    "Glæd jer altid i Herren! …"),
    (P.page_joh15,  "Johannes 15,5",         "Jeg er vintræet, I er grenene …"),
    (P.page_sl19,   "Salme 19,2",            "Himlen fortæller om Guds herlighed …"),
    (P.page_matt11, "Matthæus 11,28",        "Kom til mig, alle I, som slider jer trætte …"),
    (Q.page_gen1,   "1. Mosebog 1,1",        "I begyndelsen skabte Gud himlen og jorden."),
    (Q.page_gen9,   "1. Mosebog 9,13",       "Jeg sætter min bue i skyerne …"),
    (Q.page_sl1,    "Salme 1,3",             "Han er som et træ, der er plantet ved bækken …"),
    (Q.page_sl46,   "Salme 46,2",            "Gud er vor tilflugt og styrke …"),
    (Q.page_sl91,   "Salme 91,4",            "Han dækker dig med sine fjer …"),
    (Q.page_sl119,  "Salme 119,105",         "Dine ord er en lygte for min fod …"),
    (Q.page_sl139,  "Salme 139,14",          "Jeg takker dig, fordi jeg er underfuldt skabt …"),
    (Q.page_pred3,  "Prædikerens Bog 3,1",   "Alting har en tid …"),
    (Q.page_matt6b, "Matthæus 6,26",         "Se himlens fugle …"),
    (Q.page_gal5,   "Galaterbrevet 5,22-23", "Men Åndens frugt er kærlighed, glæde, fred …"),
]

if __name__ == "__main__":
    svgs = [P.page_cover()] + [f() for f, _, _ in VERSES] + [P.page_info([(r, t) for _, r, t in VERSES])]
    open("malebog.html", "w", encoding="utf-8").write(html_doc(svgs))
    print(len(svgs), "sider")
