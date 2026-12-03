"""P-H12 problémaadatok: 20 magyar nagyváros, haversine-távolságmátrix, körúthossz."""
import math
import numpy as np

CITIES = {"Budapest": (47.4979, 19.0402), "Debrecen": (47.5316, 21.6273), "Szeged": (46.253, 20.1414),
          "Miskolc": (48.1035, 20.7784), "Pécs": (46.0727, 18.2323), "Győr": (47.6875, 17.6504),
          "Nyíregyháza": (47.9554, 21.7167), "Kecskemét": (46.8964, 19.6897), "Székesfehérvár": (47.186, 18.4221),
          "Szombathely": (47.2307, 16.6218), "Szolnok": (47.1621, 20.1825), "Tatabánya": (47.5692, 18.4048),
          "Kaposvár": (46.3594, 17.7968), "Eger": (47.9025, 20.3772), "Veszprém": (47.0933, 17.9115),
          "Zalaegerszeg": (46.8417, 16.8416), "Sopron": (47.6817, 16.5845), "Békéscsaba": (46.6736, 21.0877),
          "Szekszárd": (46.3474, 18.7062), "Salgótarján": (48.0935, 19.7999)}
NAMES = list(CITIES)
N = len(NAMES)
EARTH_RADIUS_KM = 6371.0
OPTIMUM = 1281.6  # km, Held–Karp optimum (feladatleírás)

OPTIMAL_TOUR_NAMES = ["Budapest", "Tatabánya", "Székesfehérvár", "Veszprém", "Győr", "Sopron",
                      "Szombathely", "Zalaegerszeg", "Kaposvár", "Pécs", "Szekszárd", "Szeged",
                      "Kecskemét", "Szolnok", "Békéscsaba", "Debrecen", "Nyíregyháza", "Miskolc",
                      "Eger", "Salgótarján"]


def hav(a, b):
    """Két (szélesség, hosszúság) fokpár légvonalbeli távolsága km-ben (haversine)."""
    lat1, lon1 = map(math.radians, a)
    lat2, lon2 = map(math.radians, b)
    h = (math.sin((lat2 - lat1) / 2) ** 2
         + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2)
    return 2 * EARTH_RADIUS_KM * math.asin(math.sqrt(h))


D = np.array([[hav(CITIES[a], CITIES[b]) for b in NAMES] for a in NAMES])


def cost(tour):
    """A zárt körút hossza km-ben (az utolsó városból vissza az elsőbe)."""
    t = np.asarray(tour)
    return float(D[t, np.roll(t, -1)].sum())


def random_solution(rng):
    """Véletlen permutáció (keverés) a megadott numpy Generatorral."""
    return list(rng.permutation(N))


def nearest_neighbour(start):
    """Legközelebbi szomszéd heurisztika egy kezdővárosból (referencia)."""
    tour, left = [start], set(range(N)) - {start}
    while left:
        nxt = min(left, key=lambda j: D[tour[-1], j])
        tour.append(nxt)
        left.remove(nxt)
    return tour
