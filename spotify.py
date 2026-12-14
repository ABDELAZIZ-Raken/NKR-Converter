import asyncio
from spotdl import Spotdl
from cles_spotify import CLIENT_ID, CLIENT_SECRET

spotdl = Spotdl(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET
)

def telecharger_spotify(url_saisie,chemin_spotify, status_telechargement_spot):

    print("-> Mode Spotify sélectionné...")

    # spotDL a besoin de sa boucle asyncio, créée au démarrage, aussi dans le thread de téléchargement
    asyncio.set_event_loop(spotdl.downloader.loop)

    try:
        if url_saisie == "":
            raise Exception("Veuillez entrer une URL valide.")

        if not url_saisie.startswith("https://open.spotify.com/"):
            raise Exception("URL invalide ! Veuillez entrer un lien Spotify.")

        print("")
        print("Démarrage du téléchargement...")
        status_telechargement_spot.configure(text="Téléchargement en cours...", text_color="white")
            
        songs = spotdl.search([url_saisie])
    
        if not songs:
            raise Exception("Musique pas trouvée !")
        
        spotdl.downloader.settings["output"] = f"{chemin_spotify}/{{title}}.{{output-ext}}"

        results = spotdl.download_songs(songs)

        echecs = 0

        for elem in results:
            print("INFORMATIONS SUR LA CHANSON :")
            print("--------------------------------------------------")
            print("Nom de la chanson : ", elem[0].name)
            print("Aristes : ", elem[0].artists)
            print("Chemin vers le fichier : ", elem[1])

            # spotDL ne lève pas d'erreur quand un morceau rate : il renvoie None comme chemin
            if elem[1] is None:
                echecs = echecs + 1

        print("--------------------------------------------------")
        print("Nombre de chansons trouvées : ", len(songs))

        if echecs > 0:
            print("Nombre de chansons non téléchargées : ", echecs)
            status_telechargement_spot.configure(text=f"{echecs} chanson(s) non téléchargée(s)", text_color="red")
        else:
            status_telechargement_spot.configure(text="Téléchargement terminé !", text_color="white")
        
    
    except Exception as erreur:
        print(f"Une erreur est survenue : {erreur}")
        status_telechargement_spot.configure(text=str(erreur), text_color="red")

    finally:
        print("Merci d'avoir utilisé mon application !")






