# takes user input of song choice by genre, artist, and other user-defined inputs via natural language processing, and returns a list of songs that match the criteria, as well as playing the selected songs.

# User Input
from Playlist import selected_genre, available_genres

# while True:

print("Here are all avaliable genres:")
for x in available_genres:
    print(x)

print('\n')

genre_input = input("input a single genre: ")
selection = selected_genre(genre_input, True)

print("we reccomend these songs", '\n')
for idx, i in selection.iterrows():
    print(i['Track Name'])


