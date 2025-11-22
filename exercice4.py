import os
import datetime


os.makedirs("archives/dossier_A", exist_ok=True)
os.makedirs("archives/dossier_B", exist_ok=True)

texte_sale_massif = """
    Introduction au Python   
Ceci est un fichier avec   beaucoup de problèmes de formatage.

Des lignes vides inutiles ci-dessus.
Voici des accents à nettoyer : é, è, ê, à, ù, î, ô, ñ.
LIGNE ENTIEREMENT EN MAJUSCULES QUI DEVRA ETRE EN MINUSCULES.

    Un peu de poésie mal alignée :
Le vent souffle sur la plaine,
    La pluie tombe sans effort.
        Mais le code reste solide.

Attention aux caractères spéciaux : @, #, $, %, &.
    Fin du test de nettoyage.   

Dernière ligne avec des espaces à la fin.      
"""

with open("archives/dossier_A/note.txt", "w", encoding="utf-8") as f_note:
    f_note.write(texte_sale_massif)

grimoire_content_massif = """Le grand grimoire du code contient des secrets anciens.
Le python est un langage puissant et le serpent est son symbole.
Le développeur écrit le code sur le clavier chaque jour.
Le soleil se lève et le développeur continue de coder.
Le chat dort sur le bureau pendant que le programme tourne.
Le chien aboie au loin mais le silence règne ici.
Kayak est un mot étrange qui se lit dans les deux sens.
Le vent porte les paroles des anciens codeurs.
Le radar détecte les bugs dans le système.
Le temps passe et le code s'améliore avec le temps.
Le savoir est une arme et le livre est son fourreau.
Ressasser les erreurs permet de mieux apprendre le lendemain.
Le monde numérique est vaste et le voyage est long.
Le café est le carburant du moteur intellectuel.
Le soir, tout s'arrête, mais le serveur reste allumé.
Unique est ce mot dans ce texte, un véritable hapax.
Le niveau monte et le défi devient plus grand.
Le succès arrive pour ceux qui ont le courage de continuer.
Elle est partie coder ailleurs, dans un autre monde.
Le final approche et le script se termine bientôt.
"""

with open("grimoire.txt", "w", encoding="utf-8") as f_grimoire:
    f_grimoire.write(grimoire_content_massif)

print("Environnement de test créé avec des textes longs manuels.")

def audit_initial(dossier_racine: str):
    print(f"\n1. Démarrage de l'audit sur : {dossier_racine}")
    lignes_rapport = []

    for racine, dossiers, fichiers in os.walk(dossier_racine):
        for nom_fichier in fichiers:
            chemin_complet = os.path.join(str(racine), str(nom_fichier))
            chemin_absolu = os.path.abspath(chemin_complet)
            taille_ko = os.path.getsize(chemin_complet) / 1024
            timestamp = os.path.getmtime(chemin_complet)
            date_modif = datetime.datetime.fromtimestamp(timestamp)

            info = f"Fichier: {chemin_absolu} | Taille: {taille_ko:.2f} Ko | Date: {date_modif}"
            lignes_rapport.append(info)
            print(f"Scanné : {nom_fichier} ({taille_ko:.2f} Ko)")

    with open("audit_arborescence.txt", "w", encoding="utf-8") as f_rapport:
        f_rapport.write("\n".join(lignes_rapport))

    print("Rapport 'audit_arborescence.txt' généré.")


def nettoyer_fichiers(dossier_racine: str):
    print(f"\n2. Nettoyage des textes")

    if not os.path.exists("cleaned"):
        os.makedirs("cleaned")

    rapport_stats = []

    for racine, dossiers, fichiers in os.walk(dossier_racine):
        for nom_fichier in fichiers:
            if nom_fichier.endswith(".txt"):
                chemin_source = os.path.join(str(racine), str(nom_fichier))

                with open(chemin_source, "r", encoding="utf-8", errors="ignore") as f_lecture:
                    lignes = f_lecture.readlines()

                lignes_propre = []
                for ligne_brute in lignes:
                    ligne_stripped: str = ligne_brute.strip()
                    if not ligne_stripped:
                        continue

                    bytes_temp = ligne_stripped.encode("ascii", "ignore")
                    ligne_ascii = bytes_temp.decode()
                    ligne_finale = ligne_ascii.lower()

                    lignes_propre.append(ligne_finale)

                nom_final = "cleaned_" + nom_fichier
                chemin_final = os.path.join("cleaned", str(nom_final))

                with open(chemin_final, "w", encoding="utf-8") as f_ecriture:
                    f_ecriture.write("\n".join(lignes_propre))

                nb_lignes = len(lignes_propre)
                nb_mots = sum(len(l.split()) for l in lignes_propre)
                max_len = max([len(l) for l in lignes_propre]) if lignes_propre else 0

                rapport_stats.append(f"{nom_fichier} | Lignes: {nb_lignes} | Mots: {nb_mots} | MaxLen: {max_len}")
                print(f"Nettoyé : {nom_fichier} -> {nom_final} ({nb_lignes} lignes)")

    with open("rapport_textes.txt", "w", encoding="utf-8") as f_stats:
        f_stats.write("\n".join(rapport_stats))

    print("Nettoyage terminé.")


def analyse_lexicale(chemin_fichier: str):
    print(f"\n3. Analyse du grimoire : {chemin_fichier}")

    if not os.path.exists(chemin_fichier):
        print("Erreur : Fichier introuvable.")
        return

    with open(chemin_fichier, "r", encoding="utf-8") as f_lecture:
        lignes = f_lecture.readlines()

    tous_les_mots = []
    liste_sets_par_ligne = []

    for ligne in lignes:
        mots = ligne.lower().split()
        mots_propres = [m.strip(".,;!?") for m in mots if m.strip(".,;!?")]
        tous_les_mots.extend(mots_propres)
        liste_sets_par_ligne.append(set(mots_propres))

    frequence = {}
    for mot in tous_les_mots:
        frequence[mot] = frequence.get(mot, 0) + 1

    mots_tries = sorted(frequence.items(), key=lambda x: x[1], reverse=True)
    top_50 = mots_tries[:50]

    seuil = len(lignes) * 0.7
    mots_70_pourcent = []
    for mot in frequence.keys():
        compteur_lignes = 0
        for ligne_set in liste_sets_par_ligne:
            if mot in ligne_set:
                compteur_lignes += 1
        if compteur_lignes >= seuil:
            mots_70_pourcent.append(mot)

    hapax = [mot for mot, compte in frequence.items() if compte == 1]
    palindromes = [mot for mot in frequence.keys() if mot == mot[::-1] and len(mot) > 1]

    with open("analyse_grimoire.txt", "w", encoding="utf-8") as f_analyse:
        f_analyse.write(f"RÉSULTATS (Sur {len(lignes)} lignes)\n\n")

        f_analyse.write("TOP 50 FRÉQUENCE\n")
        f_analyse.write(str(top_50) + "\n\n")

        f_analyse.write(f"MOTS DANS + DE 70% DES LIGNES (Seuil: {seuil:.0f})\n")
        f_analyse.write(str(mots_70_pourcent) + "\n\n")

        f_analyse.write("HAPAX (Mots uniques)\n")
        f_analyse.write(str(hapax) + "\n\n")

        f_analyse.write("PALINDROMES\n")
        f_analyse.write(str(palindromes) + "\n")

    print("Analyse terminée. Résultats dans 'analyse_grimoire.txt'.")


# 3. EXÉCUTION
audit_initial("archives")
nettoyer_fichiers("archives")
analyse_lexicale("grimoire.txt")