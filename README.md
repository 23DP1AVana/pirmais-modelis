# Pirmais modelis no nulles – pingvīna dzimuma prognozēšana

Autors: Adrians Vanags

Šis projekts no neapstrādātiem Palmer Penguins datiem (Antarktīdas pingvīnu mērījumi) iztīra datus un apmāca scikit-learn lēmumu koku, kas pēc knābja izmēriem, spuras garuma, masas un sugas prognozē pingvīna dzimumu (MALE/FEMALE). Modeļa precizitāte tiek salīdzināta ar bāzes līniju (vienmēr nosaukt biežāko atbildi), un rezultāti ir izskaidroti failā `rezultati.md`.

## Faili

```
dati/
    penguins_raw.csv   – oriģinālie dati tieši tādi, kādi lejupielādēti
    AVOTS.txt          – saite, lejupielādes datums, licence
01_tirisana.py         – datu tīrīšana: dati/penguins_raw.csv -> tirs.csv
02_modelis.py          – modeļa apmācība, precizitāte, bāzes līnija, svarīgākās kolonnas
tirs.csv               – iztīrītie dati
rezultati.md           – rezultātu interpretācija un pašvērtējums
README.md              – šis fails
```

## Vajadzīgās bibliotēkas

- Python 3.9 vai jaunāks
- pandas
- scikit-learn

Instalēšana:

```
pip install pandas scikit-learn
```

## Kā palaist

Komandas jāpalaiž projekta galvenajā mapē (tur, kur ir šis README):

```
python 01_tirisana.py
python 02_modelis.py
```

1. `01_tirisana.py` izdrukā, cik rindu bija sākumā (344), cik izmestas katra iemesla dēļ un cik palika (333), un izveido `tirs.csv`. Oriģinālais fails `dati/penguins_raw.csv` netiek mainīts.
2. `02_modelis.py` nolasa `tirs.csv`, sadala datus 75/25 treniņa un testa daļā, apmāca lēmumu koku un izdrukā bāzes līniju blakus modeļa precizitātei, kolonnu svarīgumu un testa rindas, kurās modelis kļūdījās.
