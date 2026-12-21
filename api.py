# handling Spotify's API, ensuring correct keys and tokens are used for authentication and requests.
import spotipy

from spotipy.oauth2 import SpotifyOAuth

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        client_id="YOUR_CLIENT_ID",
        client_secret="YOUR_CLIENT_SECRET",
        redirect_uri="http://127.0.0.1:8888/callback",
        scope="user-modify-playback-state user-read-playback-state"
    )
)

class PlaybackController:

    def __init__(self, spotify):
        self.sp = spotify

    # Start playing selected songs
    def play(self, track_uris):

        if not track_uris:
            print("No songs selected.")
            return

        self.sp.start_playback(uris=track_uris)

    # Pause current song
    def pause(self):
        self.sp.pause_playback()

    # Resume current song
    def resume(self):
        self.sp.start_playback()

    # Skip current song
    def skip(self):
        self.sp.next_track()

    # Previous song
    def previous(self):
        self.sp.previous_track()