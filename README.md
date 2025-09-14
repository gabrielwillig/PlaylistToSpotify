# Transfer playlist from txt file to Spotify

## First steps

### Install python

Install python from the official website [Python](https://www.python.org/downloads/).

### Create a Spotify Developer App

In the official website of Spotify for Developers, setup an App as a Web API:

1. Visit [Spotify for Developers](https://developer.spotify.com/dashboard)
2. Login into your account
3. Click `Create App`
4. Fill the form, ensure the `Redirect URIs` is the same as the environment variable `REDIRECT_URI` and the `Web API` checkbox is checked.
5. Save the App
6. In the app `Basis Information`, copy the Client ID and the `Client Secret` into your envioronment variables

### Get your Spotify ID
In your spotify account:
- Click `Account`.
- Click `Edit Personal Information`.
- Copy your `Username` (should be a number, example: 12345678901).
- Place the copied username into the .env file.
### (Optional) Create a virtual environment

Run the command `python -m venv venv`, then activate it:

- Windows: `.\venv\Scripts\activate`
- Linux: `source venv/bin/activate`

### Install the python dependencies

Run the command `python -m pip install -r requirements.txt`

### Fill the enviornment variables

Ensure the .env file is created in the same level as the python script and the mandatory variables are correct filled. 

## Transfering a playlist

### Get the playlist as .txt file

Transform your playlist to a `.txt` file containing 1 song per line in the "Artist - Title" or "Title - Artist" formats.  
Is recommended to use [TuneMyMusic](https://www.tunemymusic.com/) for this step, where you can follow the sequence:

1. New Transfer
2. Select the desired source
3. Insert the playlist link or connect with your account
4. Choose `Export as File`
5. Select `TXT` format and click export
6. Start the transfer
7. Save the file

With the playlist txt file, place it in the same level as the python script and rename it to `"tracks.txt"` (or you can change the file name in the python file).

### Setup the script
- Change the `INPUT_FILE` variable with the name of your .txt file with your playlists (or maintain tracks.txt if you renamed your playlist file).
- Change the `NEW_PLAYLIST_NAME` with the desired name to your new playlist in Spotify.
- Change the `DESCRIPTION` with the desired description to your new playlist in Spotify.
- Change the `IS_PUBLIC_PLAYLIST` to True if you want to your new playlist in Spotify be public.

### Run the script

With everything set up, run the script to create a new playlist into your Spotify account and add the musics from the file with the command `python playlist_to_spotify.py`
