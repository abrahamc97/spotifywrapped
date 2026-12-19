import datetime

# Define html strings

## HEADER

headerHTML = """

<!DOCTYPE html>
<html lang="en">
<head>
 <meta charset="UTF-8">
 <title>FLH Spotify Wrapped</title>
 <link rel="stylesheet" href="style.css">
<!-- Montserrat Font -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500&display=swap" rel="stylesheet">
<!-- Lobster Font -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lobster&display=swap" rel="stylesheet">

<!-- spotify logo css -->
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.min.css">

<!-- CUSTOM CSS -->
<link rel="stylesheet" href="./style-cpy.css">
</head>


"""

def getTopArtists():
    topArtistsList = ["Thuy", "Alainite", "Remi Wolf", "Adele", "Bruno Mars"]
    return topArtistsList

def getTopGenres():
    topGenresList = ["Pop", "Alternative R&B", "Chill R&B", "Rap", "Sad Rap"]
    return topGenresList

def getMinutesAdded():
    minutesAdded = 693
    return minutesAdded

def getTopMonth():
    topMonth = "July"
    return topMonth

def getCurrentYear():
    yr = datetime.datetime.now().year
    return yr

def genSpotifyWrap():
    return
