import pyttsx3  # Bibliothèque pour la synthèse vocale (text-to-speech)
import speech_recognition as sr  # Bibliothèque pour la reconnaissance vocale
import threading

# Initialisation du moteur de synthèse vocale
engine = pyttsx3.init()

def list_voices():
    """Afficher les voix disponibles sur le système."""
    voices = engine.getProperty('voices')  # Récupérer la liste des voix
    print("Liste des voix disponibles :")
    for index, voice in enumerate(voices):
        print(f"Voix {index}: {voice.name}")
    return [(index, voice.name) for index, voice in enumerate(voices)]

def set_voice(voice_id):
    """Changer la voix en fonction de l'identifiant choisi."""
    voices = engine.getProperty('voices')  # Récupérer la liste des voix
    if voice_id < len(voices):  # Vérifier si l'ID est valide
        engine.setProperty('voice', voices[voice_id].id)  # Changer la voix
        print(f"Voix sélectionnée : {voices[voice_id].name}")
    else:
        print("Voix non valide, utilisation de la voix par défaut.")



def text_to_speech(text, voice_id=0):
    """Convertir un texte en audio avec une voix spécifique dans un thread séparé."""
    
    def speak():
        # Initialiser un moteur propre à chaque appel
        engine = pyttsx3.init()
        
        # Configurer la voix choisie
        voices = engine.getProperty('voices')
        if voice_id < len(voices):
            engine.setProperty('voice', voices[voice_id].id)
        
        # Lire le texte
        engine.say(text)
        engine.runAndWait()  # Exécuter la conversion en audio
        
        # Libérer les ressources
        engine.stop()

    # Lancer un thread pour éviter les conflits
    thread = threading.Thread(target=speak)
    thread.start()

def voice_to_text():
    """Reconnaître une commande vocale."""
    recognizer = sr.Recognizer()  # Initialiser la reconnaissance vocale
    with sr.Microphone() as source:  # Activer le micro
        print("Parlez maintenant...")
        try:
            audio = recognizer.listen(source)  # Capturer l'audio
            text = recognizer.recognize_google(audio, language="fr-FR")  # Transcrire l'audio en texte
            print(f"Vous avez dit : {text}")
            return text
        except sr.UnknownValueError:
            print("Désolé, je n'ai pas compris.")
        except sr.RequestError:
            print("Erreur de connexion à l'API.")
        return None
