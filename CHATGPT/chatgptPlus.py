# import random

# movies = {
#     101: {"title": "Interstellar", "price": 9, "seats": 20},
#     102: {"title": "Inception", "price": 8, "seats": 15},
#     103: {"title": "The Batman", "price": 10, "seats": 10},
#     104: {"title": "Gladiator", "price": 7, "seats": 12}
# }

# bookings = {}

# def vew_movies():
#     for key in movies.keys():
#         print(f"The ID: {key}")
#         print(f"Title: {movies[key]["title"]}")
#         print(f"Price: {movies[key]["price"]}")
#         if movies[key]["seats"] == 0:
#             print("Sold Out")
#         else:
#             print(f"Seats: {movies[key]["seats"]}")

#         print("-"*30)


# def book_tickets():
#     name = input("Give me your name: ")
#     movieid = int(input("Give me movie ID: "))
#     numbtick = int(input("Give me tickets: "))
#     if movieid in movies:
#         if numbtick > 0:
#             print("positive number!\n")
#             if movies[movieid]["seats"] >= numbtick:
#                 print("Enough seats!!\n")
#                 movies[movieid]["seats"] -= numbtick
#                 bookingID = random.randint(1000,9999)
#                 while bookingID in bookings:
#                  bookingID = random.randint(1000,9999)
                   
#                 tc = numbtick * movies[movieid]["price"]
#                 bookings[bookingID] = {}
#                 bookings[bookingID]["name"] = name
#                 bookings[bookingID]["movie_id"] = movieid
#                 bookings[bookingID]["tickets"] = numbtick
#                 if numbtick >= 5:
#                   bookings[bookingID]["total"] = tc - (tc*10/100)
#                   print("Congrats you have a discount!\n")
#                 else:
#                   bookings[bookingID]["total"] = tc
#                 print("Booking completed suucesfully!\n")
#                 print(f"Your booking ID is: {bookingID}")
                
#             else:
#                 print("Not enough seats :(")
                

#         else:
#             print("Please type a positive number")


#     else:
#         print("Movie does not exists :(")


# def cancel_booking():
#     bookingID = int(input("Give me your booking ID: "))
#     if bookingID in bookings:
#        movieid =  bookings[bookingID]["movie_id"]
#        movies[movieid]["seats"] +=  bookings[bookingID]["tickets"]
#        del bookings[bookingID]
#        print("Cancelation was completed succesfully!")
#     else:
#      print("This ID does not exists")    




# def search_booking():
#    bookingID = int(input("Give me booking ID: "))
#    if bookingID in bookings:
#       movieid = bookings[bookingID]["movie_id"]
#       title = movies[movieid]["title"]
#       print(f"The movie title is {title}")
#       for i,j in bookings[bookingID].items():
#            print(f"{i}: {j}")
#    else:
#       print("This booking ID does not exists")
        
            
# def cinema_statistics():
#    sold_tickets = {}
#    if len(bookings) == 0:
#       print("No bookings")
#    else:
#     print(f"Total bookings: {len(bookings)}\n")
#     total = 0
#     ttickets = 0
#     for i,j in bookings.items():
#       total += j["total"]
#       ttickets += j["tickets"]

#     for key,value in bookings.items():
#       movieid = value["movie_id"]
#       tickets = value["tickets"]

#       if movieid not in sold_tickets:
#          sold_tickets[movieid] = tickets
#       else:
#          sold_tickets[movieid] += tickets
#     maxtickets = -1
#     maxmovie = None
#     for keys, values in sold_tickets.items():
#       if maxmovie == None or values > maxtickets:
#          maxtickets = values
#          maxmovie = keys

    
#     print(f"Total tickets sold: {ttickets}\n")
#     print(f"Total profit: {total}\n")
#     average = total/len(bookings)
#     print(f"Average value: {average:.2f}$\n")
#     print(f"The movie {movies[maxmovie]["title"]} had {maxtickets} tickets sold!")
    

              
         




# while True:
#    print(""" ======CINEMA SYSTEM======
#    1. Vew movies
#    2. Book tickets
#    3. Cancel booking
#    4. Search booking
#    5. Cinema statistics
#    6. Exit
# """)
#    try:
#     option = int(input("Choose an option: "))
#     print()

#     if option == 1:
#      vew_movies()
#     elif option == 2:
#      book_tickets()
#     elif option == 3:
#      cancel_booking()
#     elif option == 4:
#      search_booking()
#     elif option == 5:
#      cinema_statistics()
#     elif option == 6:
#        print("LogOut")
#        break
#     else:
#       print("Wrong input try again")
#    except ValueError as error:
#     print(error)
#     print("Only numbers!")




      
      
      
   






























