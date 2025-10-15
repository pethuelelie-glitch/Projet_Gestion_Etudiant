import sqlite3

# --- Création / connexion à la base ---
def creer_table():
    conn = sqlite3.connect('etudiants.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS etudiants (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT,
                    prenom TEXT,
                    age INTEGER,
                    filiere TEXT
                )''')
    conn.commit()
    conn.close()

# --- Fonction pour ajouter un étudiant ---
def ajouter_etudiant(nom, prenom, age, filiere):
    conn = sqlite3.connect('etudiants.db')
    c = conn.cursor()
    c.execute("INSERT INTO etudiants (nom, prenom, age, filiere) VALUES (?, ?, ?, ?)",
              (nom, prenom, age, filiere))
    conn.commit()
    conn.close()

# --- Fonction pour rechercher un étudiant ---
def rechercher_etudiant(nom):
    conn = sqlite3.connect('etudiants.db')
    c = conn.cursor()
    c.execute("SELECT * FROM etudiants WHERE nom LIKE ?", ('%' + nom + '%',))
    resultats = c.fetchall()
    conn.close()
    return resultats

# --- Fonction pour afficher tous les étudiants ---
def afficher_etudiants():
    conn = sqlite3.connect('etudiants.db')
    c = conn.cursor()
    c.execute("SELECT * FROM etudiants")
    resultats = c.fetchall()
    conn.close()
    return resultats

# --- Fonction pour supprimer un étudiant ---
def supprimer_etudiant(nom):
    conn = sqlite3.connect('etudiants.db')
    c = conn.cursor()
    c.execute("DELETE FROM etudiants WHERE nom LIKE ?", ('%'+ nom + '%',))
    conn.commit()
    conn.close()

# --- Programme principal ---
def menu():
    creer_table()
    while True:
        print("\n=== MENU GESTION D'ÉTUDIANTS ===")
        print("1. Ajouter un étudiant")
        print("2. Rechercher un étudiant")
        print("3. Afficher tous les étudiants")
        print("4. Supprimer un étudiant")
        print("5. Quitter")
        choix = input(" Choisissez une option : ")

        if choix == '1':
            nom = input("Nom : ")
            prenom = input("Prénom : ")
            age = int(input("Âge : "))
            filiere = input("Filière : ")
            ajouter_etudiant(nom, prenom, age, filiere)
            print("✅ Étudiant ajouté avec succès !")
        elif choix == '2':
            nom = input("Nom de l'étudiant à rechercher : ")
            resultats = rechercher_etudiant(nom)
            if not resultats:
                print("❌ Etudiant non trouvé")
            else:
                for r in resultats:
                    print(f"ID: {r[0]} | {r[1]} {r[2]} | Âge: {r[3]} | Filière: {r[4]}")
        elif choix == '3':
            resultats = afficher_etudiants()
            if not resultats:
                print(" ❌ Aucun etudiant dans votre base de donné")
            else:
                for r in resultats:
                    print(f"ID: {r[0]} | {r[1]} {r[2]} | Âge: {r[3]} | Filière: {r[4]}")
        elif choix == '4':
            nom = input("Nom de l'étudiant à supprimer : ")
            supprimer_etudiant(nom)
            print("✅ Étudiant supprimé avec succès !")
        elif choix == '5':
            print("👋 Fin du programme.")
            break
        else:
            print("❌ Option invalide, réessayez.")

# --- Lancer le programme ---
menu()
