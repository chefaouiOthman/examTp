import random
def unique_valeurs(liste):
    nouvelle_liste = []
    for x in liste:
        if x not in nouvelle_liste:
            nouvelle_liste.append(x)
    return nouvelle_liste

ma_liste = [10, 5, 10, 2, 5, 8, 3]
print("Liste initial :",ma_liste)
print("Uniques :", unique_valeurs(ma_liste))

mon_tuple = tuple(ma_liste)
print(f"Statistiques:Somme={sum(mon_tuple)}, Min={min(mon_tuple)}, Max={max(mon_tuple)},Moyenne={sum(mon_tuple)/len(mon_tuple)}")

liste_alea = []
for _ in range(len(ma_liste)):
    liste_alea.append(random.randint(1, 20))
if len(ma_liste) != len(liste_alea):
    raise ValueError("Longueurs différentes")
somme_listes = []
for i in range(len(ma_liste)):
    somme = ma_liste[i] + liste_alea[i]
    somme_listes.append(somme)
print("Somme listes :", somme_listes)
temp_liste = list(ma_liste)
top_5 = []
for _ in range(5):
    if not temp_liste:
        break
    maximum = max(temp_liste)
    top_5.append(maximum)
    temp_liste.remove(maximum)
print("Top 5 :", top_5)

croissants = [ma_liste[i] for i in range(1, len(ma_liste)) if ma_liste[i] > ma_liste[i-1]]
print("Comprehension list", croissants)
def detecte_suite(liste):
    for i in range(len(liste) - 2):
        if liste[i] <= liste[i+1] <= liste[i+2]:
            return True
    return False

print("Suite détectée :", detecte_suite([1, 5, 2, 3, 4, 1]))
def est_palindrome(liste):
    longueur = len(liste)
    for i in range(longueur // 2):
        if liste[i] != liste[longueur - 1 - i]:
            return False
    return True
print("Palindrome :", est_palindrome([1, 2, 3, 2, 1]))