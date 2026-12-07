"""Bygger malebogen: python3 build.py && node topdf.js"""
import pages2 as P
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
]

if __name__ == "__main__":
    svgs = [P.page_cover()] + [f() for f, _, _ in VERSES] + [P.page_info([(r, t) for _, r, t in VERSES])]
    open("malebog.html", "w", encoding="utf-8").write(html_doc(svgs))
    print(len(svgs), "sider")
