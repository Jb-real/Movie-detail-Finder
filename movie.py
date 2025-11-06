import requests
api_key = "f21cf12e"
#http://www.omdbapi.com/?i=tt3896198&apikey=f21cf12e
end_point = "http://www.omdbapi.com/"

def fetch_movie(movie):
    param ={"apikey": api_key,
            "t": movie
    }
    response = requests.get(end_point,params=param)
    if response.status_code != 200:
        print("Error getting the movie")
        return None
    data = response.json()
    
    sort = {
        "Title": data["Title"],
        "Year": data["Year"],
        "Genre": data["Genre"],
        "Director": data["Director"],
        "Plot Summary": data["Plot"],
        "IMDb rating": data["imdbRating"]

    } 
    return sort
    
    
def run():
    print("Movie checker")  
    movie = input("Enter the movie title: ") 
    result = fetch_movie(movie)
    if result != None:
        print(f"DETAILED INFORMATION ABOUT {movie}")
        print(f"Movie Title: {result["Title"]}")
        print(f"Year of release: {result["Year"]}")
        print(f"Genre: {result["Genre"]} ")
        print(f"Movie Director is: {result["Director"]}")
        print(f"Movie PLot Summary: {result["Plot Summary"]}")
        print(f"IMDb rating: {result["IMDb rating"]}")
    else:
        print("sorry we can not fetch data for {movie}")
run()
