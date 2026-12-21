# takes user input of song choice by genre, artist, and other user-defined inputs via natural language processing, and returns a list of songs that match the criteria, as well as playing the selected songs.

# User Input
from Playlist import selected_genre, available_genres, get_track_uris
from api import PlaybackController, sp
# while True:

player = PlaybackController(sp)
print("Here are all avaliable genres:")
for x in available_genres:
    print(x)

print('\n')


genre_input = input("input genres from list, comma seperated: ").lower().split(", ")

selection = selected_genre(genre_input, False, False)

print("we reccomend these songs", '\n')

for idx, song in selection.iterrows():
    print(f"{song['Track Name']} - {song['Artist Name(s)']}")

track_uris = get_track_uris(selection)

player.play(track_uris)
