import pandas as pd

IEEJAS_FAILS = "dati/penguins_raw.csv"
IZEJAS_FAILS = "tirs.csv"

# Nolasām neapstrādāto failu; to tikai lasām, tāpēc oriģināls dati/ mapē netiek mainīts.
dati = pd.read_csv(IEEJAS_FAILS)
sakuma_rindas = len(dati)
print("Rindu skaits sākumā:", sakuma_rindas)

# Izmetam pilnīgi vienādas rindas, kamēr vēl ir visas kolonnas (arī Individual ID), jo viens un tas pats pingvīna ieraksts divreiz modelim dotu to pašu piemēru divreiz.
pirms = len(dati)
dati = dati.drop_duplicates()
izmesti_dublikati = pirms - len(dati)

# Pārdēvējam kolonnas, jo oriģinālajos nosaukumos ir atstarpes, iekavas un mērvienības, piemēram "Culmen Length (mm)", ar kurām kodā ir neērti strādāt.
dati = dati.rename(columns={
    "Species": "suga",
    "Island": "sala",
    "Culmen Length (mm)": "knabja_garums",
    "Culmen Depth (mm)": "knabja_dziļums",
    "Flipper Length (mm)": "spuras_garums",
    "Body Mass (g)": "masa",
    "Sex": "dzimums",
})

# Atstājam tikai vajadzīgās kolonnas, jo Region un Stage visās rindās ir vienādi, ID un numuri neko nepasaka par pingvīnu, bet Comments un izotopu kolonnās lielākoties ir tukšas vērtības.
dati = dati[["suga", "sala", "knabja_garums", "knabja_dziļums", "spuras_garums", "masa", "dzimums"]]

# Saīsinām sugu nosaukumus līdz pirmajam vārdam, jo oriģinālā tie ir gari un nevienādi rakstīti, piemēram "Adelie Penguin (Pygoscelis adeliae)" un "Gentoo penguin (Pygoscelis papua)".
dati["suga"] = dati["suga"].str.split(" ").str[0]

# Izmetam rindas, kur nav izmērīts neviens ķermeņa mērs, jo bez šiem skaitļiem modelim nav no kā prognozēt.
pirms = len(dati)
dati = dati.dropna(subset=["knabja_garums", "knabja_dziļums", "spuras_garums", "masa"])
izmesti_bez_mēriem = pirms - len(dati)

# Izmetam rindas bez norādīta dzimuma, jo dzimums ir tas, ko prognozēsim, un rindu bez pareizās atbildes nevar izmantot ne apmācībai, ne pārbaudei.
pirms = len(dati)
dati = dati.dropna(subset=["dzimums"])
izmesti_bez_dzimuma = pirms - len(dati)

# Pārvēršam masu un spuras garumu no daļskaitļiem uz veseliem skaitļiem, jo pandas tos nolasīja kā float tikai tukšo vērtību dēļ, bet šajos datos grami un milimetri spurai vienmēr ir veseli.
dati["masa"] = dati["masa"].astype(int)
dati["spuras_garums"] = dati["spuras_garums"].astype(int)

# Saglabājam tīros datus jaunā failā, nevis pārrakstām oriģinālu.
dati.to_csv(IZEJAS_FAILS, index=False)

print("Izmestas rindas bez ķermeņa mēriem:", izmesti_bez_mēriem)
print("Izmestas rindas bez dzimuma:", izmesti_bez_dzimuma)
print("Izmesti dublikāti:", izmesti_dublikati)
print("Kopā izmestas rindas:", sakuma_rindas - len(dati))
print("Rindu skaits beigās:", len(dati))
print("Saglabāts fails:", IZEJAS_FAILS)
