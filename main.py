import yt_dlp

def telecharger(url_saisie, choix_saisi, chemin_saisi, status_telechargement):

    try:
        if url_saisie == "":
            raise Exception("Veuillez entrer une URL valide.")

        if not url_saisie.startswith(("https://www.youtube.com/", "https://youtu.be/","https://music.youtube.com/")):
            raise Exception("URL invalide ! Veuillez entrer un lien YouTube.")

        ydl_opts = {}

        if choix_saisi == "audio":

            print("-> Mode Audio (MP3) sélectionné...")

            ydl_opts = {
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
                'outtmpl': f'{chemin_saisi}/%(title)s.%(ext)s',
            }

        elif choix_saisi == "video":

            print("-> Mode Vidéo (MP4) sélectionné...")

            ydl_opts = {
                'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]',
                'merge_output_format': 'mp4',
                'outtmpl': f'{chemin_saisi}/%(title)s.%(ext)s',
            }

        else:
            raise Exception("Choix invalide.")

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:

            print("Démarrage du téléchargement...")
            status_telechargement.configure(text="Téléchargement en cours...", text_color="white")

            ydl.download([url_saisie])

            status_telechargement.configure(text="Téléchargement terminé !", text_color="white")

            print("Téléchargement terminé !")

    except Exception as erreur:
        print(f"Une erreur est survenue : {erreur}")
        status_telechargement.configure(text=str(erreur), text_color="red")
