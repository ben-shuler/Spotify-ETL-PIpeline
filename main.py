import spotipy
from dotenv import load_dotenv 
import pandas as pd
from spotipy.oauth2 import SpotifyOAuth
import os
import sqlite3 

#Setup the API connection
load_dotenv()
client_id = os.getenv("CLIENT_ID")
client_secret = os.getenv("CLIENT_SECRET")
redirect_uri = os.getenv("REDIRECT_URI")
scope = "playlist-read-private+playlist-read-collaborative"

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id, client_secret, redirect_uri, scope))

#top_50_id = "37i9dQZEVXbLRQDuF5jeBp"
carti_playlist_id = "7dRabwP32H3bBtPxr98uDg"


#Get tracks from the selected playlist
results = sp.playlist_tracks(carti_playlist_id)
tracks = results["items"]

#Initialize arrays
track_name_arr = []
artist_arr = []
popularity_arr = []
duration_arr = []
album_arr = []
explicit_arr = []

#Add items into appropriate arrays
for item in tracks:
    track = item["track"]
    if track:
        track_name_arr.append(track["name"])
        artist_arr.append(track["artists"][0]["name"])
        popularity_arr.append(track["popularity"])
        duration_arr.append(track["duration_ms"] / 1000)
        album_arr.append(track["album"]["name"])
        explicit_arr.append(track["explicit"])

#Create dataframe
playlist_data = {
    "Track Name": track_name_arr,
    "Artist Name": artist_arr,
    "Popularity": popularity_arr,
    "Song Duration": duration_arr,
    "Album Name": album_arr,
    "Explicit": explicit_arr
}

df = pd.DataFrame(playlist_data)

#Connect and load data into the database
conn = sqlite3.connect("spotify_database.db")
df.to_sql("Top Playboi Carti Songs", conn, if_exists="replace", index=False)
conn.close()


