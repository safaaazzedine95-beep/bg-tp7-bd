
# Exo 12 : Formulaire d'insertion (Flask + MySQL)

from flask import Flask, render_template, request, redirect   # redirect : pour revenir vers /formAdd
from flaskext.mysql import MySQL                               # Step_1 : connecteur Flask-MySQL

app = Flask(__name__)          # création de l'application Flask
mysql = MySQL()                # Step_2 : création de l'objet MySQL

# Step_4 : paramètres du serveur SGBD (imposés par l'énoncé)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

mysql.init_app(app)            # Step_3 : liaison MySQL <-> Flask


# Route qui affiche le formulaire (sans CSS ni JavaScript)
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')


# Route qui reçoit les données du formulaire (méthode POST)
@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    # Récupération des données du formulaire (les name viennent du HTML)
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    # Se connecter à la base de données
    conn = mysql.connect()
    # On crée un curseur
    cursor = conn.cursor()

    # Récupérer le max ID : la prochaine insertion aura max_ID + 1
    # COALESCE évite une erreur si la table est vide (MAX renverrait NULL)
    cursor.execute("SELECT COALESCE(MAX(id), 0) FROM person")
    # Le curseur contient un tuple de tuples : on prend le premier élément
    max_ID = cursor.fetchall()[0][0]
    new_ID = max_ID + 1

    # On exécute la requête SQL (paramétrée pour éviter l'injection SQL)
    cursor.execute("INSERT INTO person (id, nom, prenom, points) VALUES (%s, %s, %s, %s)",
                   (new_ID, nom, prenom, points))

    # On confirme notre requête
    conn.commit()
    cursor.close()
    conn.close()

    # Au lieu de retourner une template, on demande d'aller à la route /formAdd
    return redirect('/formAdd')


# Lancement du serveur sur le port 5000
if __name__ == '__main__':
    app.run(port=5000, debug=True)