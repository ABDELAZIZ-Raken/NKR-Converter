<div align="center">

<img src="youtube.png" alt="YouTube" height="60">&nbsp;&nbsp;&nbsp;<img src="spotify.png" alt="Spotify" height="60">

# NKR Converter

**Convertisseur YouTube / Spotify en MP3 et MP4, avec une interface graphique.**

![Python](https://img.shields.io/badge/Python-3.12-000000?style=for-the-badge&logo=python&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-UI-E10600?style=for-the-badge)
![Windows](https://img.shields.io/badge/Windows-.exe-000000?style=for-the-badge&logo=windows&logoColor=white)

[**Télécharger le .exe**](https://github.com/ABDELAZIZ-Raken/NKR-Converter/releases)

</div>

---

## Aperçu

<p align="center">
  <img src="docs/screenshot.png" alt="Onglet YouTube" width="49%">
  <img src="docs/screenshot-spotify.png" alt="Onglet Spotify" width="49%">
</p>

## Fonctionnalités

- **YouTube** : téléchargement en **audio MP3** (192 kbps) ou en **vidéo MP4** (meilleure qualité disponible)
- **Spotify** : téléchargement d'un titre ou d'une **playlist** en MP3
- **Playlists** YouTube et Spotify prises en charge
- Choix du **dossier de téléchargement**
- Messages d'état dans l'appli : en cours, terminé, ou erreur en rouge
- L'interface reste utilisable pendant le téléchargement
- Interface sombre noir / blanc / rouge

## Installation

### Option 1 : le .exe (Windows)

1. Télécharger `NKR Converter.exe` dans les [Releases](https://github.com/ABDELAZIZ-Raken/NKR-Converter/releases)
2. Installer **FFmpeg** et **Deno**, nécessaires pour la conversion et pour YouTube :
   ```powershell
   winget install Gyan.FFmpeg
   winget install DenoLand.Deno
   ```
3. Lancer `NKR Converter.exe`

### Option 2 : depuis le code source

Prérequis : Python 3.12, FFmpeg et Deno (voir ci-dessus).

```powershell
git clone https://github.com/ABDELAZIZ-Raken/NKR-Converter.git
cd NKR-Converter
pip install -r requirements.txt
```

Pour la partie Spotify, créer une application sur le [dashboard Spotify Developer](https://developer.spotify.com/dashboard), puis copier `cles_spotify_exemple.py` en `cles_spotify.py` et y coller son `CLIENT_ID` et son `CLIENT_SECRET`.

```powershell
python interface.py
```

### Recompiler le .exe

```powershell
pip install pyinstaller
python -m PyInstaller --noconfirm "NKR Converter.spec"
```

Le `.exe` est créé dans `dist/`.

## Structure du projet

| Fichier | Rôle |
|---|---|
| `interface.py` | Interface graphique (CustomTkinter) |
| `main.py` | Téléchargement YouTube (yt-dlp) |
| `spotify.py` | Téléchargement Spotify (spotDL) |
| `cles_spotify_exemple.py` | Modèle pour les clés de l'API Spotify |
| `NKR Converter.spec` | Configuration PyInstaller pour générer le `.exe` |

## Technologies

- [Python](https://www.python.org/)
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) pour l'interface
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) pour YouTube
- [spotDL](https://github.com/spotDL/spotify-downloader) pour Spotify
- [FFmpeg](https://ffmpeg.org/) pour la conversion audio et vidéo
- [PyInstaller](https://pyinstaller.org/) pour le `.exe`

## Avertissement

Projet réalisé dans un cadre **personnel et éducatif** (BTS SIO, option SLAM).
Il n'est pas affilié à YouTube ni à Spotify. Ne téléchargez que des contenus dont vous avez le droit de faire une copie, dans le respect du droit d'auteur et des conditions d'utilisation de ces plateformes.

## Auteur

**ABDELAZIZ Raken** · Étudiant en BTS SIO SLAM · [Profil GitHub](https://github.com/ABDELAZIZ-Raken)
