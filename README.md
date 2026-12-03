# python_youtube_downloader
A lightweight Python CLI tool to download high-quality audio from single YouTube videos or entire playlists.
# YouTube Audio Downloader 🎵

A simple and fast Python utility for extracting and downloading audio from YouTube links. Whether you need a single track or an entire playlist, this tool automates the process and saves files in your preferred audio format.

## ✨ Features
* **Single Video Support:** Download audio directly from any standard YouTube video URL.
* **Full Playlist Support:** Automatically fetch and download every track in a YouTube playlist.
* **High-Quality Audio:** Extracts the best available audio stream (e.g., MP3, M4A, WAV).
* **Custom Output Directory:** Organize your downloads into designated folders.
* **Metadata Tagging:** Automatically preserves video titles and basic track info.

## 🛠️ Prerequisites
* Python 3.8 or higher
* `yt-dlp` (or `pytube`)
* `FFmpeg` (required for audio conversion to MP3)

## 🚀 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd your-repo-name
   ```

2. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

Run the script and paste a YouTube video or playlist link when prompted:

```bash
python main.py
```

* **For a single track:** Paste the direct video URL (`https://youtube.com...`).
* **For a playlist:** Paste the playlist URL (`https://youtube.com...`).

## ⚠️ Disclaimer
This project is intended for personal and educational use only. Please respect copyright laws and YouTube's Terms of Service when downloading content.

## 📄 License
Distributed under the MIT License. See `LICENSE` for more information.
