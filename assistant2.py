import pyttsx3
import speech_recognition as sr

# Initialiser le moteur de synthèse vocale
engine = pyttsx3.init()

def list_voices():
    """Afficher les voix disponibles"""
    voices = engine.getProperty('voices')
    print("Liste des voix disponibles :")
    for index, voice in enumerate(voices):
        print(f"Voix {index}: {voice.name}")
    return voices

def set_voice(voice_id):
    """Changer la voix"""
    voices = engine.getProperty('voices')
    if voice_id < len(voices):
        engine.setProperty('voice', voices[voice_id].id)
        print(f"Voix sélectionnée : {voices[voice_id].name}")
    else:
        print("Voix non valide, utilisation de la voix par défaut.")

def text_to_speech(text):
    """Convertir le texte en audio"""
    engine.say(text)
    engine.runAndWait()

def voice_to_text():
    """Reconnaître la commande vocale"""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Parlez maintenant...")
        try:
            audio = recognizer.listen(source)
            text = recognizer.recognize_google(audio, language="fr-FR")
            print(f"Vous avez dit : {text}")
            return text
        except sr.UnknownValueError:
            print("Désolé, je n'ai pas compris.")
        except sr.RequestError:
            print("Erreur de connexion.")
        return None

# Programme principal
if __name__ == "__main__":
    print("Assistant vocal activé.")
    
    # Étape 1 : Afficher les voix disponibles
    voices = list_voices()
    
    # Étape 2 : Demander à l'utilisateur de choisir une voix
    try:
        voice_choice = int(input("Entrez le numéro de la voix que vous voulez utiliser : "))
        set_voice(voice_choice)
    except ValueError:
        print("Entrée non valide. Utilisation de la voix par défaut.")
    
    # Étape 3 : Boucle principale
    while True:
        print("Dites 'quitter' pour arrêter.")
        command = voice_to_text()
        if command:
            if "quitter" in command:
                text_to_speech("Au revoir !")
                break
            else:
                text_to_speech(f"Vous avez dit : {command}")
