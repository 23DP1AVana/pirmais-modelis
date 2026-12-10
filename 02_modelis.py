import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Nolasām iztīrītos datus.
dati = pd.read_csv("tirs.csv")

# X ir pazīmes (no kā prognozējam), y ir mērķis (ko prognozējam) - pingvīna dzimums.
# Sugu pārvēršam 0/1 kolonnās (one-hot), jo modelis saprot tikai skaitļus.
X = pd.get_dummies(dati[["suga", "knabja_garums", "knabja_dziļums", "spuras_garums", "masa"]], columns=["suga"])
y = dati["dzimums"]

# Sadalām datus: 75% treniņam, 25% testam; stratify saglabā vienādu tēviņu/mātīšu proporciju abās daļās.
X_tren, X_test, y_tren, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
print("Treniņa rindas:", len(X_tren), " Testa rindas:", len(X_test))

# Apmācām lēmumu koku; max_depth=4 ierobežo koka dziļumu, lai tas neiemācītos treniņa datus no galvas.
modelis = DecisionTreeClassifier(max_depth=4, random_state=42)
modelis.fit(X_tren, y_tren)

# Modeļa precizitāte uz testa datiem.
prognozes = modelis.predict(X_test)
modela_precizitate = accuracy_score(y_test, prognozes)

# Bāzes līnija: biežākā atbilde treniņa datos, ko "nosauktu" katram testa pingvīnam.
biezaka_atbilde = y_tren.value_counts().idxmax()
bazes_precizitate = (y_test == biezaka_atbilde).mean()

print()
print("Bāzes līnija (vienmēr '" + biezaka_atbilde + "'):", round(bazes_precizitate, 3))
print("Modeļa precizitāte:                ", round(modela_precizitate, 3))
if modela_precizitate > bazes_precizitate:
    print("Modelis pārspēj bāzes līniju par", round((modela_precizitate - bazes_precizitate) * 100, 1), "procentpunktiem.")
else:
    print("Modelis NEPĀRSPĒJ bāzes līniju.")

# Kolonnu svarīgums: cik ļoti katra kolonna palīdzēja kokam sadalīt datus.
svarigums = pd.Series(modelis.feature_importances_, index=X.columns).sort_values(ascending=False)
print()
print("Kolonnu svarīgums:")
print(svarigums.round(3).to_string())
print()
print("Divas svarīgākās kolonnas:", svarigums.index[0], "un", svarigums.index[1])

# Izdrukājam testa rindas, kurās modelis kļūdījās (rindas numurs = rinda failā tirs.csv, skaitot no 0).
kludas = dati.loc[X_test.index[prognozes != y_test]].copy()
kludas["prognoze"] = prognozes[prognozes != y_test]
print()
print("Testa rindas, kurās modelis kļūdījās (" + str(len(kludas)) + "):")
print(kludas.to_string())
