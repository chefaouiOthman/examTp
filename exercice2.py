etudiants = {
    101: {'nom': 'Ali', 'notes': [12, 15, 14]},
    102: {'nom': 'othman', 'notes': [8, 9, 11]},
    103: {'nom': 'Chaimae', 'notes': [15, 15, 16]}
}

etudiants[104] = {'nom': 'ahmed', 'notes': [10, 10]}
etudiants[102]['notes'].append(12)
del etudiants[104]

def calculer_moyenne(notes):
    if not notes: return 0
    return sum(notes) / len(notes)
meilleurs=[]
for id_etudiant, infos in etudiants.items():
    moy = calculer_moyenne(infos['notes'])
    if moy >= 14:
        meilleurs.append(infos['nom'])
print("Meilleurs eleves :", meilleurs)

dict_inverse = {}
for id_etudiant,infos in etudiants.items():
    moy = round(calculer_moyenne(infos['notes']), 2)
    if moy not in dict_inverse:
        dict_inverse[moy] = []
    dict_inverse[moy].append(infos['nom'])
print("Dict inverse :",dict_inverse)
dupliquee = []
for id_etudiant, infos in etudiants.items():
    notes=infos['notes']
    if len(notes)!=len(set(notes)):
        dupliquee.append(infos['nom'])
print("Notes dupliquees :", dupliquee)
liste_etudiants = []
for id_e, infos in etudiants.items():
    infos['moyenne'] = calculer_moyenne(infos['notes'])
    liste_etudiants.append(infos)
tri_nom = sorted(liste_etudiants, key=lambda x: x['nom'])
print("Tri par nom :", [e['nom'] for e in tri_nom])
tri_moyenne = sorted(liste_etudiants, key=lambda x: x['moyenne'],reverse=True)
print("Par Moyenne :", [f"{e['nom']} ({e['moyenne']:.2f})" for e in tri_moyenne])
tri_nb_notes = sorted(liste_etudiants, key=lambda x: len(x['notes']),reverse=True)
print("Par Nb de notes :", [f"{e['nom']} ({len(e['notes'])} notes)" for e in tri_nb_notes])
progress = []
for id_e, infos in etudiants.items():
    notes = infos['notes']
    moy_globale = calculer_moyenne(notes)
    if len(notes) >= 2:
        moy_derniers = calculer_moyenne(notes[-2:])
        if moy_derniers > moy_globale:
            progress.append(infos['nom'])
print("\nEn progres :", progress)

print(" Pour la question 9 , on reprend avec la base de donnees actuelle , et on cree un Nouveau dictionnaire ")
nouveaux_etudiants = {
    102: {'nom': 'othman (V2)', 'notes': [18, 19, 20]},
    105: {'nom': 'oumaima', 'notes': [12, 14]}
}
etudiants_fusionnes=etudiants.copy()
for id_new, infos_new in nouveaux_etudiants.items():
    if id_new not in etudiants_fusionnes:
        etudiants_fusionnes[id_new]=infos_new
        print(f"On a ajoute: {infos_new['nom']} (ID {id_new})")
    else:
        moy_nouvelle=calculer_moyenne(infos_new['notes'])
        infos_actuelles = etudiants_fusionnes[id_new]
        moy_actuelle = calculer_moyenne(infos_actuelles['notes'])
        if moy_nouvelle > moy_actuelle:
            etudiants_fusionnes[id_new] = infos_new
            print(f"Mis a jour : ID {id_new} (Meilleure moyenne : {moy_nouvelle:.2f} vs {moy_actuelle:.2f})")
        else:
            print(f"Ignore : ID {id_new} (L'ancienne moyenne est meilleure)")
print("Liste Finale")
for id_e, infos in etudiants_fusionnes.items():
    print(f"{infos['nom']} : {infos['notes']}")