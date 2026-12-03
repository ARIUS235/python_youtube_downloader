
import os
import yt_dlp

DOWNLOAD_FOLDER = "Downloaded Songs"
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)


def download(url, playlist=False):

    options = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(
            DOWNLOAD_FOLDER,
            "%(title)s.%(ext)s"
        ),
        "noplaylist": not playlist,
        "progress_hooks": [progress_hook],
        "ignoreerrors": True,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
    }

    try:
        with yt_dlp.YoutubeDL(options) as downloader:
            downloader.download([url])

        print("\nDownload process completed!")

    except Exception as error:
        print("\nError:", error)


def progress_hook(data):

    if data["status"] == "downloading":
        percent = data.get("_percent_str", "")
        print(f"\rDownloading: {percent}", end="")

    elif data["status"] == "finished":
        print("\nProcessing audio...")


def main():

    while True:

        print("\n================================")
        print("       YOUTUBE DOWNLOADER")
        print("================================")
        print("1. Download Single Song")
        print("2. Download Playlist")
        print("3. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            url = input("\nEnter video URL: ")
            download(url, playlist=False)

        elif choice == "2":
            url = input("\nEnter playlist URL: ")
            download(url, playlist=True)

        elif choice == "3":
            print("Exiting downloader...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
