# -*- coding: utf-8 -*-
# Exo16 : Mini-application de gestion des personnes (Flask + MySQL)
# Routes : / , /formAdd , /addPerson , /formUpdate , /updatePerson ,
#          /formDelete , /deletePerson , /dataJson

from flask import Flask, render_template, request, redirect
# Import du connecteur Flask_MySQL
from flaskext.mysql import MySQL

# Création de l'application Flask
app = Flask(__name__)

# Création de l'objet MySQL
mysql = MySQL()

# Paramètres de connexion au serveur SGBD
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

# Liaison du connecteur MySQL avec l'application Flask
mysql.init_app(app)



# Fonction utilitaire : lit toutes les lignes de la table person

def lire_personnes():
    # Connexion à la base de données et création du curseur
    conn = mysql.connect()
    cursor = conn.cursor()
    # Lecture de toutes les lignes, triées par id
    cursor.execute("SELECT id, nom, prenom, points FROM person ORDER BY id")
    data = cursor.fetchall()
    cursor.close()
    return data



# Route / : page d'accueil, affiche le tableau des personnes

@app.route('/')
def index():
    data = lire_personnes()
    # Nombre de lignes et total des points (affichés en bas du tableau)
    nb_lignes = len(data)
    total_points = sum(row[3] for row in data if row[3] is not None)
    return render_template('index.html', data=data,
                           nb_lignes=nb_lignes, total_points=total_points)



# Route /formAdd : affiche le formulaire d'ajout

@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')



# Route /addPerson : insère une personne puis retourne à /

@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    # Récupération des données du formulaire
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    conn = mysql.connect()
    cursor = conn.cursor()

    # Calcul du prochain id : dernier id + 1 (0 si la table est vide)
    cursor.execute("SELECT MAX(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    if max_ID is None:
        max_ID = 0
    new_ID = max_ID + 1

    # Insertion (requête paramétrée)
    cursor.execute(
        "INSERT INTO person (id, nom, prenom, points) VALUES (%s, %s, %s, %s)",
        (new_ID, nom, prenom, points)
    )

    # Confirmation de la requête
    conn.commit()
    cursor.close()

    # Retour à la page d'accueil
    return redirect('/')



# Route /formUpdate : affiche le formulaire de modification

@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')



# Route /updatePerson : modifie une personne puis retourne à /

@app.route('/updatePerson', methods=["POST"])
def doUpdatePerson():
    # Récupération des données du formulaire
    id = request.form["valId"]
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    conn = mysql.connect()
    cursor = conn.cursor()

    # Mise à jour de la ligne qui a cet id
    cursor.execute(
        "UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
        (nom, prenom, points, id)
    )

    conn.commit()
    cursor.close()

    # Retour à la page d'accueil
    return redirect('/')



# Route /formDelete : affiche le formulaire de suppression

@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')



# Route /deletePerson : supprime une personne puis retourne à /

@app.route('/deletePerson', methods=["POST"])
def deletePerson():
    # Récupération de l'id saisi
    id = request.form["valId"]

    conn = mysql.connect()
    cursor = conn.cursor()

    # Suppression de la ligne qui a cet id
    cursor.execute("DELETE FROM person WHERE id=%s", (id,))

    conn.commit()
    cursor.close()

    # Retour à la page d'accueil
    return redirect('/')



# Route /dataJson : affiche le contenu de la table au format JSON
# (équivalent du bouton "Console Tableau" du TP6)

@app.route('/dataJson')
def dataJson():
    data = lire_personnes()
    # Conversion des tuples en liste de dictionnaires (sérialisable en JSON)
    personnes = [
        {"id": row[0], "nom": row[1], "prenom": row[2], "points": row[3]}
        for row in data
    ]
    return render_template('dataJson.html', personnes=personnes)


# Lancement du serveur sur le port 5000
if __name__ == '__main__':
    app.run(port=5000, debug=True)