# Ensuring up-to-date collection of main playlist, storing and retrieving songs based on given criteria

# Get Playlist

# Compare Current Playlist with any Updates to the Playlist

# Select Songs by Genre, put in an array

# After ensuring that works design a function that selects songs based on any of these identifiers
# (Track Name,Album Name,Artist Name(s),Release Date,Duration (ms),Popularity,Explicit,Added By,Added At,Genres,Record Label,Danceability,Energy,Key,Loudness,Mode,Speechiness,Acousticness,Instrumentalness,Liveness,Valence,Tempo,Time Signature)

# Play Selected song

import pandas as pd

data = pd.read_csv("./data/Music(Remastered).csv")
# print(data.count())

# print(data.describe())
# print(data.info())
# print(data.columns)
# print(data['Genres'].dtype)


data['Genres'] = data['Genres'].str.split(',')
cleaned_data = data.dropna(subset=['ISRC', 'Genres']).copy()

available_genres = set(genre for genres in cleaned_data['Genres'] for genre in genres)
available_genres = sorted(available_genres)

# print(available_genres)

# first = cleaned_data.iloc[0]
# print(first['Genres'])

def selected_genre(genres, match_all, invert): # inclusive means songs with at least one of the given genres if true, else pick the songs with all tags
    search_genres = set(genres)

    if match_all:
        mask = cleaned_data['Genres'].apply(lambda song_genres: search_genres.issubset(set(song_genres)))
    else:
        mask = cleaned_data['Genres'].apply(lambda song_genres: not search_genres.isdisjoint(set(song_genres)))

    if invert:
        mask = ~mask
    return cleaned_data[mask].copy()

def get_track_uris(data):
    return [f"spotify:track:{track_id}" for track_id in data['Track URI'].dropna()]

# if inclusive, if at least one item in the genres matches one of the search filters, take it
# if at least one of the items in genres dosent match whats in the search filters, avoid it