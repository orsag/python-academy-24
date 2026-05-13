from sys import argv

from pytube import YouTube

link = argv[1]
yt = YouTube(link)

print(f"Title: {yt.title} | Views {yt.views}")

yd = yt.streams.get_by_resolution("720p")

yd.download("/Users/martinorsag/Downloaded")

print("Completed!")
