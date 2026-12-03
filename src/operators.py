"""Genetikus operátorok permutációkra: versengő szelekció, OX, inverzió."""


def tournament(pop, costs, rng, k):
    """k-s versengő szelekció (minimalizálás). A győztes MÁSOLATÁT adja vissza,
    így a későbbi mutáció nem írhatja felül a populációban (pl. az elitben) lévő egyedet."""
    idx = rng.choice(len(pop), size=k, replace=False)
    winner = min(idx, key=lambda i: costs[i])
    return pop[winner][:]


def order_crossover(p1, p2, rng):
    """OX (order crossover): p1 egy véletlen szelete a helyén marad, a többi
    pozíciót p2 városai töltik ki p2 sorrendjében, a szelet utántól körbeérve.
    A szülőket nem módosítja, egy utódot ad vissza."""
    n = len(p1)
    a, b = sorted(rng.choice(n, size=2, replace=False))
    child = [None] * n
    child[a:b + 1] = p1[a:b + 1]
    used = set(p1[a:b + 1])
    fill = [c for c in (p2[(b + 1 + i) % n] for i in range(n)) if c not in used]
    pos = [(b + 1 + i) % n for i in range(n - (b - a + 1))]
    for p, c in zip(pos, fill):
        child[p] = c
    return child


def inversion(tour, rng):
    """Inverziós mutáció: egy véletlen szakasz megfordítása (2-opt lépés).
    TSP-n él-alapú: pontosan két élt cserél le. Új listát ad vissza."""
    n = len(tour)
    a, b = sorted(rng.choice(n, size=2, replace=False))
    return tour[:a] + tour[a:b + 1][::-1] + tour[b + 1:]


def is_permutation(t, n):
    """Igaz, ha t a 0..n-1 számok egy permutációja."""
    return len(t) == n and sorted(t) == list(range(n))
