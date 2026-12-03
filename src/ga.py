"""GA-ciklus ELITE paraméterrel, kiértékelési költségvetéssel és naplózással."""
import numpy as np
from .problem import cost, random_solution, N
from .operators import tournament, order_crossover, inversion


def edge_diversity(pop):
    """Diverzitás = 1 − (páronként közös irányítatlan élek átlagos aránya).
    Élgyakorisági számlálással O(POP·N), nem kell minden párt összevetni."""
    P = len(pop)
    counts = {}
    for t in pop:
        for i in range(N):
            a, b = t[i], t[(i + 1) % N]
            e = (a, b) if a < b else (b, a)
            counts[e] = counts.get(e, 0) + 1
    shared_pairs = sum(c * (c - 1) / 2 for c in counts.values())
    mean_shared = shared_pairs / (P * (P - 1) / 2) / N
    return 1.0 - mean_shared


def run_ga(seed, elite, pop_size, budget, tour_k, pc, pm, target):
    """Egy GA-futás. Generációs csere: az ELITE legjobb változatlanul átmegy,
    a többi hely utódokkal telik meg. A futás akkor áll le, ha elfogyott a
    `budget` számú fitneszkiértékelés (az elitet nem értékeljük újra). Új generáció
    csak akkor indul, ha teljesen belefér a maradék keretbe, így a populációméret
    mindig állandó; a ténylegesen felhasznált kiértékelések száma (`evals_used`)
    legfeljebb POP − ELITE − 1-gyel marad el a kerettől.

    Visszaad: dict generációnkénti naplóval (evals, best = a populáció aktuális
    legjobbja, best_so_far = valaha látott legjobb, mean, diversity), a végső
    eredményekkel és azzal, hogy hányadik kiértékelésnél érte el a `target`-et."""
    rng = np.random.default_rng(seed)
    pop = [random_solution(rng) for _ in range(pop_size)]
    costs = [cost(t) for t in pop]
    evals = pop_size
    best_ever = min(zip(costs, pop))
    evals_to_target = evals if best_ever[0] <= target else None
    log = {"evals": [], "best": [], "best_so_far": [], "mean": [], "diversity": []}

    def record():
        log["evals"].append(evals)
        log["best"].append(min(costs))
        log["best_so_far"].append(best_ever[0])
        log["mean"].append(float(np.mean(costs)))
        log["diversity"].append(edge_diversity(pop))

    record()
    while evals + (pop_size - elite) <= budget:
        order = np.argsort(costs)
        new_pop = [pop[i][:] for i in order[:elite]]
        new_costs = [costs[i] for i in order[:elite]]
        while len(new_pop) < pop_size:
            p1 = tournament(pop, costs, rng, tour_k)
            p2 = tournament(pop, costs, rng, tour_k)
            child = order_crossover(p1, p2, rng) if rng.random() < pc else p1
            if rng.random() < pm:
                child = inversion(child, rng)
            c = cost(child)
            evals += 1
            new_pop.append(child)
            new_costs.append(c)
            if c < best_ever[0]:
                best_ever = (c, child[:])
                if evals_to_target is None and c <= target:
                    evals_to_target = evals
        pop, costs = new_pop, new_costs
        record()

    i = int(np.argmin(costs))
    return {"seed": seed, "elite": elite, **log,
            "evals_used": evals, "final_pop_best": costs[i], "final_best_ever": best_ever[0],
            "solution": [int(x) for x in best_ever[1]], "evals_to_target": evals_to_target}
