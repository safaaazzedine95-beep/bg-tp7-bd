# -*- coding: utf-8 -*-
# Exo15 : CRUD complet sur la table person (Flask + MySQL)
# Insertion, mise à jour, suppression et sélection

from flask import Flask, render_template, request, redirect
# Step_1 : import du connecteur Flask_MySQL
from flaskext.mysql import MySQL

# Création de l'application Flask
app = Flask(__name__)

# Step_2 : création de l'objet MySQL
mysql = MySQL()

# Step_4 : paramètres de connexion au serveur SGBD
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

# Step_3 : liaison du connecteur MySQL avec l'application Flask
mysql.init_app(app)



# Route / : affiche toutes les personnes de la table person

@app.route('/')
def index():
    # Connexion à la base de données et création du curseur
    conn = mysql.connect()
    cursor = conn.cursor()

    # Requête SQL : lecture de toutes les lignes de la table person
    cursor.execute('SELECT * FROM person')

    # fetchall() renvoie toutes les lignes sous forme de tuple de tuples
    data = cursor.fetchall()
    cursor.close()

    # On envoie les données à la template index.html
    return render_template('index.html', data=data)



# Route /formAdd : affiche le formulaire d'insertion

@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')



# Route /addPerson : insère une personne dans la table person

@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    # Récupération des données du formulaire
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    # Connexion à la base de données et création du curseur
    conn = mysql.connect()
    cursor = conn.cursor()

    # Récupérer le max ID pour calculer le prochain id
    cursor.execute("SELECT MAX(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    # Si la table est vide, max_ID vaut None : on repart de 0
    if max_ID is None:
        max_ID = 0
    new_ID = max_ID + 1

    # Requête SQL d'insertion (paramétrée)
    cursor.execute(
        "INSERT INTO person (id, nom, prenom, points) VALUES (%s, %s, %s, %s)",
        (new_ID, nom, prenom, points)
    )

    # Confirmation de la requête et fermeture du curseur
    conn.commit()
    cursor.close()

    # Redirection vers le formulaire d'ajout
    return redirect('formAdd')



# Route /formUpdate : affiche le formulaire de mise à jour

@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')



# Route /updatePerson : modifie une personne selon son id

@app.route('/updatePerson', methods=["POST"])
def doUpdatePerson():
    # Récupération des données du formulaire
    id = request.form["valId"]
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    # Connexion à la base de données et création du curseur
    conn = mysql.connect()
    cursor = conn.cursor()

    # Requête UPDATE sur la ligne dont l'id correspond
    cursor.execute(
        "UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
        (nom, prenom, points, id)
    )

    # Confirmation de la requête et fermeture du curseur
    conn.commit()
    cursor.close()

    # Retour au formulaire de mise à jour
    return redirect('/formUpdate')



# Route /formDelete : affiche le formulaire de suppression

@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')



# Route /deletePerson : supprime une personne selon son id

@app.route('/deletePerson', methods=["POST"])
def deletePerson():
    # Récupération de l'id saisi dans le formulaire
    id = request.form["valId"]

    # Connexion à la base de données et création du curseur
    conn = mysql.connect()
    cursor = conn.cursor()

    # Requête DELETE : on supprime la ligne qui a cet id
    cursor.execute("DELETE FROM person WHERE id=%s", (id,))

    # Confirmation de la requête et fermeture du curseur
    conn.commit()
    cursor.close()

    # Retour au formulaire de suppression
    return redirect('/formDelete')


# Lancement du serveur sur le port 5000
if __name__ == '__main__':
    app.run(port=5000, debug=True)