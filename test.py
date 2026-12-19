# richu's code

import spotipy
from spotipy.oauth2 import SpotifyOAuth
import calendar
import operator
import secret

scope = ['playlist-read-private','playlist-read-collaborative', 'user-follow-read','user-top-read']

redirect = 'http://localhost:8888/callback'

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=secret.cid,
client_secret= secret.secret, redirect_uri=redirect, scope=scope))

# results = sp.current_user_recently_played(limit=50, after=None, before=None)
#
# for idx, item in enumerate(results['items']):
#     track = item['track']
#     print(idx, track['artists'][0]['name'], " – ", track['name'])

userProfile = sp.current_user()
#has playlist ids
playlists = {}
#how many songs each user added
frequent_users = {}

def get_playlists():
    userInfo = sp.current_user_playlists(50, 0)

    for idx, item in enumerate(userInfo['items']):
        playlist = userInfo['items']
        #print(playlist)
        userId = playlist[idx]['owner']
        #print(idx, playlist[idx]['name'], "-", playlist[idx]['id'], "-", userId['id'])
        username = userId['id']
        collaborative = playlist[idx]['collaborative']
        if (username == 'chris.a147' or username == 'jasminey100') and collaborative == True:
            #print(username, "-", collaborative)
            playlists[idx] = playlist[idx]['id']

def total_minutes():
    totalTime = 0
    for i in playlists:
        playlistInfo = sp.playlist(playlists[i], fields=None, market=None, additional_types=('track', ))
    #print(playlistInfo['tracks']['total'])
        totalTime +=  get_duration(playlistInfo)
    #track_info = playlistInfo['tracks']['items'][i]
    #totalMintues += track_info['track']['duration_ms']

    #print ("Total minutes added: %d hours, %d minutes, %d seconds" % (hours, minutes, seconds))
    minutes = totalTime/60000
    print("%d total minutes of music added." % minutes)
    return minutes

def get_duration(playlistInfo):
    milleseconds = 0
    numOfTracks = playlistInfo['tracks']['total']
    for idx, tracks in enumerate(playlistInfo['tracks']['items']):
        track_info = playlistInfo['tracks']['items'][idx]
        milleseconds += track_info['track']['duration_ms']
    return milleseconds

def max_month():
    maxTotal = 0
    for i in playlists:
        playlistInfo = sp.playlist(playlists[i], fields=None, market=None, additional_types=('track', ))
        total = playlistInfo['tracks']['total']

        if total > maxTotal:
            maxTotal = total
            month = playlistInfo['tracks']['items'][0]['added_at']

    playlistYear = month[0:4]
    playlistMonth = calendar.month_name[int(month[5:7])]
    print("The", playlistMonth, playlistYear, "playlist had the most songs added with", maxTotal, "of em.")
    return playlistMonth + playlistYear

def frequent_contributor():
    for i in playlists:
        #playlistInfo = sp.playlist('7c4rGgx6XwRp3DsRirJGlh', fields=None, market=None, additional_types=('track', ))
        playlistInfo = sp.playlist(playlists[i], fields=None, market=None, additional_types=('track', ))
        add_contributor(playlistInfo)
    sorted_d = dict( sorted(frequent_users.items(), key=operator.itemgetter(1),reverse=True))
    print(sorted_d)
    return sorted_d

def add_contributor(playlistInfo):
    for idx, tracks in enumerate(playlistInfo['tracks']['items']):
        userId = playlistInfo['tracks']['items'][idx]['added_by']['id']
        displayName = secret.displayNames.get(userId)
        if displayName in frequent_users:
            temp = {displayName: frequent_users.get(displayName)+1}
            frequent_users.update(temp)
        else:
            frequent_users[displayName] = 1

# def get_displayNames():
#     for i in playlists:
#         #playlistInfo = sp.playlist('7c4rGgx6XwRp3DsRirJGlh', fields=None, market=None, additional_types=('track', ))
#         playlistInfo = sp.playlist(playlists[i], fields=None, market=None, additional_types=('track', ))
#         for idx, tracks in enumerate(playlistInfo['tracks']['items']):
#             userId = playlistInfo['tracks']['items'][idx]['added_by']['id']
#             # userInfo = sp.user(userId)
#             # userId = userInfo['display_name']
#             if userId not in displayNames:
#                 userInfo = sp.user(userId)
#                 displayName = userInfo['display_name']
#                 displayNames[userId] = displayName


get_playlists()
#get_displayNames()
total_minutes()
max_month()
frequent_contributor()
#print(playlists)
