from flask import Flask, render_template, request  # Importer Flask et ses fonctionnalités
from assistant import text_to_speech, list_voices  # Importer les fonctions principales

# Initialiser l'application Flask
app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    """Page principale pour l'interface utilisateur."""
    voices = list_voices()  # Récupérer la liste des voix
    message = ""
    if request.method == "POST":  # Si un formulaire est soumis
        text = request.form["text"]  # Récupérer le texte soumis
        voice_id = int(request.form["voice_id"])  # Récupérer l'ID de la voix choisie
        text_to_speech(text, voice_id)  # Convertir le texte en audio
        message = "Texte converti en audio avec succès !"  # Message de confirmation
    return render_template("index.html", voices=voices, message=message)  # Renvoyer la page HTML

if __name__ == "__main__":
    app.run(debug=True)  # Lancer l'application Flask en mode débogage
