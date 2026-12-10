# Rezultāti: pingvīna dzimuma prognozēšana

Autors: Adrians Vanags

## Kas ir šie dati un no kurienes tie nāk?

Dati ir par 344 pingvīniem no trim sugām (Adelie, Chinstrap, Gentoo), kas izmērīti uz trim salām Antarktīdā (Biscoe, Dream, Torgersen) 2007.–2009. gadā. Tos savāca pētniece Dr. Kristen Gorman un Palmer Station Antarctica LTER pētījumu programma. Es lejupielādēju neapstrādāto versiju `penguins_raw.csv` no GitHub repozitorija `allisonhorst/palmerpenguins` (saite un datums ir failā `dati/AVOTS.txt`, licence CC0).

Oriģinālajā failā ir 344 rindas un 17 kolonnas: suga, sala, knābja garums un dziļums, spuras garums, ķermeņa masa, dzimums, olu dēšanas datums, asins izotopu mērījumi, komentāri u.c.

## Kas ar datiem bija nepareizi un ko es ar tiem izdarīju?

| Problēma | Ko izdarīju | Izmestas rindas |
|---|---|---|
| 2 rindās nav neviena ķermeņa mēra (knābis, spura, masa ir `NA`) | Izmetu šīs rindas | **2** |
| 11 rindās nav norādīts dzimums (2 no tām jau bija izmestas iepriekšējā solī) | Izmetu atlikušās rindas bez dzimuma | **9** |
| Dublikāti | Pārbaudīju, dublikātu nebija | **0** |
| Kolonnu nosaukumos ir atstarpes, iekavas un mērvienības, piem. `Culmen Length (mm)` | Pārdēvēju par īsiem nosaukumiem, piem. `knabja_garums` | – |
| Sugu nosaukumi gari un nevienādi rakstīti (`Adelie Penguin (Pygoscelis adeliae)`, `Gentoo penguin (...)`) | Atstāju tikai pirmo vārdu: `Adelie`, `Gentoo`, `Chinstrap` | – |
| Masa un spuras garums nolasījās kā daļskaitļi (`3750.0`) tikai tukšo vērtību dēļ | Pēc tukšo rindu izmešanas pārvērtu par veseliem skaitļiem | – |
| Kolonnas `Comments` (290 tukšas), izotopu kolonnas (13–14 tukšas), kā arī `Region` un `Stage` (visās rindās vienādas) | Izmetu šīs kolonnas, nevis rindas, jo prognozei tās nav vajadzīgas | – |

**Kopā: sākumā 344 rindas, izmestas 11, palika 333 rindas** un 7 kolonnas (`tirs.csv`).

## Ko modelis prognozē un cik labi?

Modelis (lēmumu koks, `DecisionTreeClassifier`, `max_depth=4`) prognozē pingvīna **dzimumu** (MALE/FEMALE) pēc sugas, knābja garuma, knābja dziļuma, spuras garuma un masas. Dati sadalīti 75% treniņam (249 rindas) un 25% testam (84 rindas).

| | Precizitāte uz testa datiem |
|---|---|
| Bāzes līnija (vienmēr saka "MALE") | **0.500** |
| Lēmumu koks | **0.869** |

Modelis pārspēj bāzes līniju par **36,9 procentpunktiem**. Starpība ir vērā ņemama: bāzes līnija ir kā monētas mešana (testā ir 42 tēviņi un 42 mātītes), bet modelis pareizi nosauc dzimumu 73 no 84 pingvīniem un kļūdās 11 gadījumos. Jāņem vērā, ka testa kopa ir maza (84 rindas), tāpēc ar citu datu sadalījumu precizitāte varētu atšķirties par dažiem procentiem, taču tik lielu starpību no 50% tas nemainītu.

## Kuras divas kolonnas izrādījās svarīgākās un vai tas ir loģiski?

1. **knabja_dziļums** – svarīgums 0,558
2. **masa** – svarīgums 0,332

Tas ir loģiski, jo pingvīnu tēviņi parasti ir smagāki un ar resnāku (dziļāku) knābi nekā tās pašas sugas mātītes. Piemēram, Gentoo mātīšu vidējā masa ir ~4680 g, bet tēviņu ~5485 g; Adelie mātītēm vidējais knābja dziļums ir 17,6 mm, tēviņiem 19,1 mm.

Pārsteidzoši bija tas, ka suga modelim gandrīz nebija svarīga (svarīgums 0–0,005). Domāju, ka tā ir tāpēc, ka knābja dziļums jau "pasaka" sugu: Gentoo pingvīniem knābis ir daudz plānāks (~14–16 mm) nekā pārējām divām sugām (~17–19 mm). Koks vispirms izmanto masu un knābja dziļumu, lai atdalītu Gentoo, un tad tās pašas kolonnas, lai atšķirtu tēviņus no mātītēm. Tātad daļa no knābja dziļuma svarīguma patiesībā ir sugas informācija.

## Viena konkrēta rinda, kurā modelis kļūdās

`tirs.csv` rinda ar indeksu **234** (faila 236. rinda, skaitot virsrakstu):

| suga | sala | knabja_garums | knabja_dziļums | spuras_garums | masa | dzimums | prognoze |
|---|---|---|---|---|---|---|---|
| Gentoo | Biscoe | 47.5 | 15.0 | 218 | 4950 | **FEMALE** | **MALE** |

Kāpēc, manuprāt, modelis kļūdījās: šī ir Gentoo mātīte, kas ir lielāka par vidējo mātīti – masa 4950 g (vidēji mātītēm ~4680 g) un knābja dziļums 15,0 mm (vidēji ~14,2 mm). Kokā ir noteikums: ja masa > 3712 g **un** knābja dziļums ≤ 14,85 mm, tad tas ir Gentoo zars, kur mātītes atšķir pēc masas. Šim pingvīnam knābja dziļums ir 15,0 mm, t.i. tikai par 0,15 mm vairāk par robežu, tāpēc tas nonāca "lielo pingvīnu" zarā, kur visās lapās atbilde ir MALE. Tas nozīmē, ka modelis sugu nosaka netieši pēc knābja dziļuma un pingvīniem, kas ir tuvu robežai, tas kļūdās. Arī citas kļūdas ir līdzīgas – gandrīz visas ir lielas mātītes, ko modelis nosauca par tēviņiem.

## Ko ar šo modeli NEDRĪKST darīt?

Šo modeli **nedrīkst izmantot, lai zoodārzā vai audzētavā noteiktu pingvīnu dzimumu un pēc tā veidotu vairošanās pārus**. Iemesli:

- modelis kļūdās aptuveni katrā 8. gadījumā (13%), un nepareizi sastādīts pāris nozīmē zaudētu vairošanās sezonu;
- modelis ir apmācīts tikai uz trīs sugām savvaļā no trim Antarktīdas salām; zoodārzā pingvīni barojas citādi un to masa var būt pavisam cita, bet citas sugas (piem., Humboldta vai Āfrikas pingvīni) modelis vispār nav redzējis;
- dzimumu var droši noteikt ar DNS analīzi no spalvas vai asins parauga, tāpēc nav iemesla riskēt ar 87% precizitāti.

## Pašvērtējums

Izdevās izveidot pilnu ķēdi no neapstrādātiem datiem līdz modelim, kas ievērojami pārspēj bāzes līniju (0,869 pret 0,500), un saprast, kāpēc tieši knābja dziļums un masa ir svarīgākās kolonnas. Neizdevās pilnībā izmantot sugas informāciju, jo koks sugu ņēma vērā tikai netieši caur knābja dziļumu, tāpēc lielas mātītes tika sajauktas ar tēviņiem. Nākamreiz es pārbaudītu modeli ar krustenisko validāciju (cross-validation), nevis tikai vienu sadalījumu, un pamēģinātu katrai sugai atsevišķu modeli vai pazīmes, kas salīdzina pingvīnu ar savas sugas vidējo.
