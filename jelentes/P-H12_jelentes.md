---
title: "P-H12 – Az elitizmus hatása (ELITE = 0, 1, 5) egy 20 városos magyar TSP-n"
subtitle: "Rövid jelentés · BIGYÓ Gyakorlótér, Haladó szint"
author: "Csiki Balázs"
date: "2026. november"
lang: hu
---

**Készítette:** Csiki Balázs · **Feladat:** P-H12 · **Notebook:** `P-H12_elitizmus_TSP.ipynb` · **Napló:** `results/runs.json`

## 1. A kérdés

Mennyit számít, hány legjobb egyed megy át változatlanul a következő generációba? Ugyanabban a GA-vázban három változatot hasonlítottam össze (ELITE = 0, 1, 5) a 20 legnagyobb magyar város légvonalbeli (haversine) körútján. Az ismert optimum 1281,6 km, a cél az optimum + 3% (≤ 1320,0 km).

**Elvárt eredmény (`EXPECTED`):** minden változat legjobb futása ≤ 1320,0 km, és a különbségek a mediánban és a boxploton látszanak.

## 2. Módszer

- **Ábrázolás és fitnesz:** a városok permutációja, költség = a zárt körút hossza km-ben. Épség-ellenőrzés: a megadott optimális körút 1281,6 km, a legközelebbi szomszéd Budapestről 1428,8 km, a legjobb kezdőpontból 1313,9 km; mindhárom egyezik a feladatleírással.
- **Operátorok:** versengő szelekció (k = 3, másolatot ad vissza), OX keresztezés, inverziós mutáció (egy szakasz megfordítása, ami pontosan két élt cserél). 2000 véletlen teszt igazolja, hogy az utód mindig érvényes permutáció, és a szülők nem változnak.
- **GA-ciklus:** generációs csere; az `ELITE` legjobb egyed változatlanul átmegy, a többi hely utódokkal telik meg. Az elitet nem értékeljük újra.
- **Paraméterek:** POP = 100, PC = 0,9, PM = 0,2 utódonként, 30 000 fitneszkiértékelés futásonként. Egy rövid próbafutás alapján választottam, változatonként nem hangoltam.
- **Kísérlet:** 3 változat × 20 seed (42–61). Egy seed mindhárom változatnál ugyanazt a kezdőpopulációt adja. A ténylegesen felhasznált keret 29 930 és 30 000 között van (≤ 0,3% eltérés).
- **Mérőszámok:** végső minőség = a végső populáció legjobbja; gyorsaság = hányadik kiértékelésnél lett először ≤ 1320 km a valaha látott legjobb; diverzitás = 1 − a páronként közös élek átlagos aránya.
- **Statisztika:** medián, IQR, átlag ± szórás, kétoldali Mann–Whitney U-próba páronként, Bonferroni-korrekcióval (küszöb 0,05 / 3 ≈ 0,0167). A gyorsaság-próbában a célt el nem érő futások a keretnél rosszabb (cenzorált) értéket kapnak, így minden futás benne van, nem csak a sikeresek.
- **Reprodukálhatóság:** a notebook „Futtatás mind” után kb. 100 s alatt fut le, és újrafuttatáskor bitre ugyanazt a `runs.json`-t adja (ellenőrizve 2026-11-27-én).

## 3. Eredmények

| ELITE | medián (km) | Q1–Q3 (km) | átlag ± szórás | cél elérve valaha | végső ≤ cél | kiért. a célig (medián*) |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 1320,2 | 1287,9–1334,8 | 1314,9 ± 27,1 | 14 / 20 | 10 / 20 | 8 988 |
| 1 | **1295,2** | 1281,6–1318,8 | 1302,8 ± 24,9 | **17 / 20** | **17 / 20** | 5 967 |
| 5 | 1317,8 | 1287,9–1340,6 | 1323,3 ± 39,0 | 11 / 20 | 11 / 20 | 5 745 |

\* csak a célt elérő futásokon számolva. Mindhárom változat legjobb futása elérte az optimumot (1281,6 km).

**Mann–Whitney-próba (p-értékek):**

| pár | végső minőség | gyorsaság (cenzorált) |
|:-:|:-:|:-:|
| 0 vs 1 | 0,106 | **0,014 (szignifikáns)** |
| 0 vs 5 | 0,626 | 0,813 |
| 1 vs 5 | 0,053 | 0,154 |

![Végső minőség 20 futáson (bal: végső populáció legjobbja, jobb: valaha látott legjobb). Szaggatott: optimum, pontozott: cél.](abrak/boxplot.png)

![Tanulási görbék: medián vonal, IQR sáv. Felül a populáció aktuális legjobbja, középen az átlag, alul a diverzitás.](abrak/gorbek.png)

## 4. Elvárt–kapott táblázat

| elvárt | kapott | teljesül-e | magyarázat |
|---|---|:-:|---|
| ELITE = 0: legjobb futás ≤ 1320,0 km | 1281,6 km | igen | a 20 futás legjobbja eléri az optimumot |
| ELITE = 1: legjobb futás ≤ 1320,0 km | 1281,6 km | igen | a 20 futás legjobbja eléri az optimumot |
| ELITE = 5: legjobb futás ≤ 1320,0 km | 1281,6 km | igen | a 20 futás legjobbja eléri az optimumot |
| a különbségek látszanak a mediánban és a boxploton | E0: 1320,2; E1: 1295,2; E5: 1317,8 km | részben | a mediánok eltérnek, de végső minőségben nem szignifikáns; gyorsaságban a 0 vs 1 igen |

## 5. Értelmezés

Az `EXPECTED` első fele teljesül: mindhárom változat legalább egyszer megtalálta az optimumot. A legjobb kompromisszum az ELITE = 1: ennek a legkisebb a mediánja, és itt ér célba a legtöbb futás. Végső minőségben azonban 20 futással a különbség nem szignifikáns, ezért ez csak tendencia. Gyorsaságban viszont az ELITE = 1 szignifikánsan hamarabb éri el a célt, mint az ELITE = 0.

Elit nélkül a GA elveszíti a már megtalált jó körutakat: a populáció legjobbjának görbéje egyik ELITE = 0 futásban sem monoton, és a célt elérő 14 futásból 4 a végére visszaesik 1320 km fölé. Ez a feladatleírásban várt viselkedés. Az ELITE = 5 az ellenkező hibát mutatja: a diverzitás mediánja már kb. 4 700 kiértékelésnél 0,1 alá esik (ELITE = 1: kb. 6 400, ELITE = 0: kb. 8 600). A populáció így korán egy rossz körút köré konvergál, ezért itt ragad a legtöbb futás a cél fölött (9/20). Kb. 10 000 kiértékelés után mindhárom változat diverzitása 0,04–0,05 körül van, így a keret második fele alig hoz javulást.

## 6. Korlátok és következő lépés

- 20 futás kevés a végső minőség kis különbségeihez. 30 vagy több seed kellene.
- A paramétereket (POP, PC, PM, keret) nem hangoltam. Más beállítás mellett az elitizmus hatása eltérhet.
- Hogy az ELITE = 5 hátránya valóban a korai konvergenciából jön-e, azt diverzitásmegőrzéssel lehetne ellenőrizni: nagyobb PM, újraindítás konvergenciánál, vagy 2-opt lokális keresés.

## Források

- A feladat adatai, Colab-csonkja és elvárt eredménye: BIGYÓ Gyakorlótér (Sapientia EMTE), 2026.
- Davis, L. (1985). Applying adaptive algorithms to epistatic domains. *Proc. IJCAI-85* (OX keresztezés).
- Lin, S. (1965). Computer solutions of the traveling salesman problem. *Bell System Technical Journal* 44(10) (2-opt / inverzió).
- Eiben, A. E., Smith, J. E. (2015). *Introduction to Evolutionary Computing*, 2. kiadás, Springer, 4–5. fejezet.
- Mann, H. B., Whitney, D. R. (1947). *Annals of Mathematical Statistics* 18(1).
- NumPy, SciPy, Matplotlib dokumentáció.
