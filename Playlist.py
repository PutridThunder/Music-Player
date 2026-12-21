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

def selected_genre(genre, inclusive):
    if(inclusive):
        return cleaned_data[cleaned_data['Genres'].apply(lambda x: genre in x if isinstance(x, list) else False)].copy()
    else:
        return cleaned_data[cleaned_data['Genres'].apply(lambda x: genre not in x if isinstance(x, list) else False)].copy()

old_school_hip_hop_test = selected_genre('old school hip hop', False)

# print(old_school_hip_hop_test['Genres'])