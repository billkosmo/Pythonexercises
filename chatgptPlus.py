import random

movies = {
    101: {"title": "Interstellar", "price": 9, "seats": 20},
    102: {"title": "Inception", "price": 8, "seats": 15},
    103: {"title": "The Batman", "price": 10, "seats": 10},
    104: {"title": "Gladiator", "price": 7, "seats": 0}
}

bookings = {}

def vew_movies():
    for key in movies.keys():
        print(f"The ID: {key}")
        print(f"Price: {movies[key]["price"]}")
        if movies[key]["seats"] == 0:
            print("Sold Out")
        else:
            print(f"Seats: {movies[key]["seats"]}")

        print("-"*30)







vew_movies()



