import os
import customtkinter as ctk
from tkinter import filedialog
from main import telecharger
from spotify import telecharger_spotify
import sys
import threading


# ==================================
# FONCTIONS COMMUNES
# ==================================

def chemin_telechargement(variable):
    chemin = filedialog.askdirectory(
        title="Sélectionnez le dossier de téléchargement",
        initialdir=variable.get(),
        mustexist=True
    )

    if chemin:
        variable.set(chemin)
        print("Chemin modifié :", variable.get())

def chemin_telechargement_spotify(variable):
    chemin = filedialog.askdirectory(
        title="Sélectionnez le dossier de téléchargement",
        initialdir=variable.get(),
        mustexist=True
    )

    if chemin:
        variable.set(chemin)
        print("Chemin modifié :", variable.get())

# ==================================
# ICONES ET CHEMIN DES RESSOURCES
# ==================================

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# ==================================
# COULEURS ET VARIABLES
# ==================================

couleur_fond = "#0D0D0D"
couleur_carte = "#1A1A1A"
couleur_texte = "#FFFFFF"
couleur_gris = "#9A9A9A"
couleur_rouge = "#E10600"
couleur_rouge_hover = "#A30400"

ctk.set_appearance_mode("dark")

# ==================================
# FENETRE PRINCIPALE
# ==================================

fenetre = ctk.CTk(fg_color=couleur_fond)
fenetre.iconbitmap(resource_path("logo.ico"))
fenetre.title("NKR Converter")
fenetre.geometry("800x600")
fenetre.resizable(False, False)

choix = ctk.StringVar(value="audio")
chemin_yt = ctk.StringVar(value=os.getcwd())
chemin_spotify = ctk.StringVar(value=os.getcwd())


# ==================================
# ELEMENTS COMMUNS
# ==================================

frame_header = ctk.CTkFrame(fenetre, fg_color=couleur_carte, corner_radius=0, height=60)
frame_header.pack(side="top", fill="x")

titre = ctk.CTkLabel(
    frame_header,
    text="NKR Converter",
    font=("Arial", 22, "bold"),
    text_color=couleur_texte
)
titre.pack(side="left", padx=20, pady=12)

button_quitter = ctk.CTkButton(
    frame_header,
    text="✕  Quitter",
    font=("Arial", 12, "bold"),
    fg_color="transparent",
    hover_color=couleur_rouge_hover,
    border_color=couleur_rouge,
    border_width=2,
    width=100,
    command=fenetre.destroy
)
button_quitter.pack(side="right", padx=20, pady=12)


# ==================================
# ONGLETS
# ==================================

onglets = ctk.CTkTabview(
    fenetre,
    fg_color=couleur_carte,
    segmented_button_selected_color=couleur_rouge,
    segmented_button_selected_hover_color=couleur_rouge_hover,
    corner_radius=15
)
onglets.pack(expand=True, fill="both", padx=20, pady=20)

onglet_youtube = onglets.add("YouTube")
onglet_spotify = onglets.add("Spotify")

# ==================================
# CREATION DE L'ONGLET YOUTUBE
# ==================================

def creer_onglet_youtube(parent):

    # ==================================
    # CONSIGNES
    # ==================================

    consignes = ctk.CTkLabel(
        parent,
        text="Entrez un lien YouTube et choisissez le format",
        font=("Arial", 20, "bold"),
        text_color=couleur_texte
    )

    consignes.pack(pady=(25, 15))

    # ==================================
    # ENTRY URL
    # ==================================

    url = ctk.CTkEntry(
        parent,
        width=450,
        height=40,
        placeholder_text="https://www.youtube.com/...",
        border_color=couleur_rouge
    )

    url.pack(pady=10)

    # ==================================
    # CHOIX DU FORMAT
    # ==================================

    frame_choix = ctk.CTkFrame(parent, fg_color="transparent")
    frame_choix.pack(pady=15)

    button_audio = ctk.CTkRadioButton(
        frame_choix,
        text="Audio MP3",
        variable=choix,
        value="audio",
        fg_color=couleur_rouge,
        hover_color=couleur_rouge_hover
    )

    button_video = ctk.CTkRadioButton(
        frame_choix,
        text="Vidéo MP4",
        variable=choix,
        value="video",
        fg_color=couleur_rouge,
        hover_color=couleur_rouge_hover
    )

    button_audio.pack(side="left", padx=40)
    button_video.pack(side="left", padx=40)

    # ==================================
    # BOUTON TELECHARGER
    # ==================================

    button_telecharger = ctk.CTkButton(
        parent,
        text="Télécharger",
        font=("Arial", 14, "bold"),
        fg_color=couleur_rouge,
        hover_color=couleur_rouge_hover,
        width=200,
        height=45,
        corner_radius=10,
        command=lambda: threading.Thread(
            target=telecharger,
            args=(url.get(), choix.get(), chemin_yt.get(), status_telechargement),
            daemon=True
        ).start()
    )

    button_telecharger.pack(pady=15)

    # ==================================
    # MESSAGE DE TELECHARGEMENT
    # ==================================

    status_telechargement = ctk.CTkLabel(
        parent,
        text="",
        font=("Arial", 12, "bold"),
        text_color=couleur_texte,
        wraplength=600
    )

    status_telechargement.pack(pady=5)

    # ==================================
    # BOUTON CHEMIN DE TELECHARGEMENT
    # ==================================

    button_chemin = ctk.CTkButton(
        parent,
        text="Changer le chemin de téléchargement",
        font=("Arial", 12, "bold"),
        fg_color="transparent",
        border_color=couleur_gris,
        border_width=1,
        hover_color="#2A2A2A",
        height=35,
        command=lambda: chemin_telechargement(chemin_yt)
    )

    button_chemin.pack(side="bottom", pady=(5, 15))

    chemin_actuel = ctk.CTkLabel(
        parent,
        textvariable=chemin_yt,
        font=("Arial", 11),
        text_color=couleur_gris
    )

    chemin_actuel.pack(side="bottom")


# ==================================
# CREATION DE L'ONGLET SPOTIFY
# ==================================

def creer_onglet_spotify(parent):

    # ==================================
    # CONSIGNES
    # ==================================

    consignes = ctk.CTkLabel(
        parent,
        text="Entrez un lien Spotify ou une playlist",
        font=("Arial", 20, "bold"),
        text_color=couleur_texte
    )

    consignes.pack(pady=(25, 15))

    # ==================================
    # ENTRY URL
    # ==================================

    url_spot = ctk.CTkEntry(
        parent,
        width=450,
        height=40,
        placeholder_text="https://open.spotify.com/...",
        border_color=couleur_rouge
    )

    url_spot.pack(pady=10)

    # ==================================
    # BOUTON TELECHARGER
    # ==================================

    button_telecharger = ctk.CTkButton(
        parent,
        text="Télécharger",
        font=("Arial", 14, "bold"),
        fg_color=couleur_rouge,
        hover_color=couleur_rouge_hover,
        width=200,
        height=45,
        corner_radius=10,
        command=lambda: threading.Thread(
            target=telecharger_spotify,
            args=(url_spot.get(), chemin_spotify.get(), status_telechargement_spot),
            daemon=True
        ).start()
    )

    button_telecharger.pack(pady=(35, 15))

    # ==================================
    # MESSAGE DE TELECHARGEMENT
    # ==================================

    status_telechargement_spot = ctk.CTkLabel(
        parent,
        text="",
        font=("Arial", 12, "bold"),
        text_color=couleur_texte,
        wraplength=600
    )

    status_telechargement_spot.pack(pady=5)

    # ==================================
    # BOUTON CHEMIN DE TELECHARGEMENT
    # ==================================

    button_chemin = ctk.CTkButton(
        parent,
        text="Changer le chemin de téléchargement",
        font=("Arial", 12, "bold"),
        fg_color="transparent",
        border_color=couleur_gris,
        border_width=1,
        hover_color="#2A2A2A",
        height=35,
        command=lambda: chemin_telechargement_spotify(chemin_spotify)
    )

    button_chemin.pack(side="bottom", pady=(5, 15))

    chemin_actuel = ctk.CTkLabel(
        parent,
        textvariable=chemin_spotify,
        font=("Arial", 11),
        text_color=couleur_gris
    )

    chemin_actuel.pack(side="bottom")


# ==================================
# CREATION DES INTERFACES
# ==================================

creer_onglet_youtube(onglet_youtube)
creer_onglet_spotify(onglet_spotify)


# ==================================
# LANCEMENT
# ==================================

fenetre.mainloop()
