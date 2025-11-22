import time
def performance(func):
    def remplacant(*args, **kwargs):
        start = time.time()
        nb_params = len(args)
        result = func(*args, **kwargs)
        end = time.time()
        print(f"[Perf] Temps: {end - start:.5f}s | Params: {nb_params}")
        return result

    return remplacant
@performance
def analyser(*nums, arrondi=False, **options):
    if not nums:
        raise ValueError("Aucun nombre fourni !")
    data = list(nums)

    if options.get('strict_positive') and any(n <= 0 for n in data):
        raise ValueError("Nombres négatifs interdits !")

    func = options.get('func')
    if func:
        data = [func(n) for n in data]

    if options.get('unique'):
        data = list(set(data))

    action = options.get('action', 'somme')
    if action == 'somme':
        resultat = sum(data)
    elif action == 'moyenne':
        resultat = sum(data) / len(data) if data else 0
    elif action == 'tri':
        resultat = sorted(data)
    elif action == 'min':
        resultat = min(data)
    elif action == 'max':
        resultat = max(data)
    else:
        resultat = None

    if arrondi and isinstance(resultat, (int, float)):
        resultat = round(resultat, 2)

    return resultat


# Tests Exercice 3
print("Test 1 (Somme simple) :", analyser(1, 2, 3, 4, 5))
print("Test 2 (Moyenne/Unique):", analyser(10, 20, 10, 30, action='moyenne', unique=True))
print("Test 3 (Func Lambda)  :", analyser(1, 5, 10, action='tri', func=lambda x: x * 2))

try:
    print("Test 4 (Erreur)       :", analyser())
except ValueError as e:
    print(f"Erreur interceptée : {e}")