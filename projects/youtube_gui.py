import tkinter
from sys import argv

import customtkinter
from pytube import YouTube


def start_download():
    try:
        ytLink = input_bar.get()
        ytObject = YouTube(ytLink, on_progress_callback=on_progress)
        video = ytObject.streams.get_by_resolution("720p")
        title.configure(text=ytObject.title)
        video.download()
        finishLabel.configure(text="Downloaded!", text_color="white")
        input_bar.configure(text="")
    except Exception as error:
        finishLabel.configure(text="Youtube link is invalid!", text_color="red")
        print(error)


def on_progress(stream, chunk, bytes_remaining):
    total_size = stream.filesize
    bytes_downloaded = total_size - bytes_remaining
    percentage_completion = bytes_downloaded / total_size * 100
    percentage = str(int(percentage_completion))
    progress.configure(text=percentage + "%")
    progress.update()
    progressBar.set(float(percentage_completion / 100))


# System settings
customtkinter.set_appearance_mode("System")
customtkinter.set_default_color_theme("blue")

# Out app frame
app = customtkinter.CTk()
app.geometry("720x480")
app.title("YouTube Downloader")

# UI Elements
title = customtkinter.CTkLabel(app, text="Insert a youtube link")
title.pack(padx=10, pady=10)

# Link input
url_address = tkinter.StringVar()
input_bar = customtkinter.CTkEntry(app, width=350, height=40, textvariable=url_address)
input_bar.pack()

# Finished Downloading
finishLabel = customtkinter.CTkLabel(app, text="")
finishLabel.pack()

# Progress percentage
progress = customtkinter.CTkLabel(app, text="0%")
progress.pack()

progressBar = customtkinter.CTkProgressBar(app, width=400)
progressBar.set(0)
progressBar.pack(padx=10, pady=10)


# Download Button
download = customtkinter.CTkButton(
    app, text="Download", height=40, command=start_download
)
title.pack(padx=10, pady=10)
download.pack(padx=20, pady=30)

# Run app in loop
app.mainloop()
