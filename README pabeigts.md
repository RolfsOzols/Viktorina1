Viktorinas Spele

Interaktiva viktorinas spele, izstradāta Python valodā ar Tkinter grafisku biblioteku.

Projekta apraksts

Viktorinas Spele ir galddatora lietojumprogramma, kura speletajs atbild uz 10 jautajumiem ar 4 atbilzu variantiem katram. Katram jautajumam ir 15 sekunzu laika limits. Programma uzrada reallaika atgriezenisko saiti pec katras atbildes un gala rezultatu ekrana.

 Uzstadīšana un palaišana

 Prasibas

- Python 3.10 vai jaunaka versija
- Tkinter 

 Palaišana

Lejupieladē failu:

    git clone https://github.com/tavs-lietotajvards/viktorina

Parvietojies uz mapi:

    cd viktorina

Palaid programmu:

    python viktorina.py

Papildu biblioteku instalacija nav nepieciešama. Tkinter ir ieklauts Python standarta pakotne.



Ka spelēt

1. Ievadi savu vardu sakuma ekrana un nospied SAKT SPELI
2. Katram jautajumam ir 4 atbilzu varianti (A, B, C, D)
3. Izveleties atbildi pirms 15 sekunzu taimeris sasniedz nulli
4. Pec atbildes redzesi, vai atbildeji pareizi
5. Speles beigas tiek paradits gala rezultats ar statistiku

Funkcijas

Jautajumu jaukšana — katru reizi jautajumi paradās cita seciba.

Taimeris — 15 sekundes katram jautajumam, josla mainas no zala uz dzeltenu un sarkanu.

Atgriezeniska saite — pec atbildes pareiza atbilde tiek iezimeta zala krasa.

Statistika — gala ekrana redzami pareizie, nepareizie atbildes un laika beigu gadijumi.

Ievades validacija — programma nepielaus tukshu vai parāk isu varda ievadi.

Spelēt velreiz — pec speles beigas var sakt no jauna bez restartešanas.


Failu struktura

    viktorina/
    |
    |-- viktorina.py      # Galvenais programmas fails
    |-- README.md         # Šis fails



Izmantotās tehnoloģijas

- Python 3.10+ — programmeshan as valoda
- Tkinter — grafiskas saskarnes biblioteka
- random — jautajumu sajaukšanai


Autors

Rolfs Ozols un palīgrīki/brālēns