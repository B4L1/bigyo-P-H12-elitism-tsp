# P-H12 – Az elitizmus hatása (0, 1, 5 elit) a TSP-n

BIGYÓ egyéni projekt (Haladó) – Csiki Balázs.

Genetikus algoritmus 20 magyar város utazóügynök-feladatán (OX keresztezés + inverziós mutáció). Kérdés: hogyan hat az elitek száma (0, 1, 5) a konvergenciára, a végeredményre és a diverzitásra. Variánsonként ≥ 20 futás, cél ≤ 1320,0 km (optimum 1281,6 km).

## Tartalom

- `P-H12_elitizmus_TSP.ipynb` – a teljes kísérlet és kiértékelés
- `src/` – a GA (`ga.py`), operátorok, feladat és statisztika
- `results/runs.json` – az összes futás naplója
- `jelentes/` – rövid jelentés (Markdown + PDF) és a benne szereplő ábrák
- `requirements.txt`

## Futtatás

```bash
pip install -r requirements.txt
jupyter notebook P-H12_elitizmus_TSP.ipynb
```

A notebook kb. 90 másodperc alatt fut le.
