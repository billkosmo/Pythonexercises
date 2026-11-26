spots = {
    101: {"type": "Tent", "price": 15, "available": True},
    102: {"type": "Tent", "price": 15, "available": True},
    201: {"type": "Cabin", "price": 45, "available": True},
    202: {"type": "Cabin", "price": 45, "available": True},
    301: {"type": "Caravan", "price": 30, "available": True}
}

reservations = {}

def makereserv():
    id = int(input("Give me reserved ID: "))
    if id in reservations:
        print("Already found")
    else:
        reservations[id] = {}
        name = input("Give me your name: ")
        age = int(input("Give me your age: "))
        if age >= 18:
            print("You are above 18! nice")
            spot_id = int(input("Give me the Spot ID: "))
            if spot_id in spots:
                print("Valid spot ID")
                if spots[spot_id]["available"] == True:
                    print("There is availability")
                    days = int(input("For how many days? "))
                    if days > 0:
                        spots[spot_id]["available"] = False
                        total_cost = days * spots[spot_id]["price"]
                        reservations[id] = {
                                "name":name,
                                "age": age,
                                "spot": spot_id,
                                "days": days,
                                "total": total_cost}
                    else:
                        print("Negative days??")                            

                else:
                    print("No room for you :(")
            else:
               print("Unvalid spot ID")
             
        else:
            print("You have to be 18 and older to make a reservation :(")
       
       
            
      
def cancel():
    id = int(input("Give me reserved ID: "))
    if id not in reservations:
        print("You dont have a reservation")
    else:
        spot_id = reservations[id]["spot"]
        spots[spot_id]["available"] = True
        del reservations[id]
        print("Cancelation complited")



def vewall():
  if not reservations:
     print("The dict is empty")
  else:
    for key,values in reservations.items():
        print(f"""Reservation ID: {key}
Customer name: {values["name"]}
Spot ID: {values["spot"]}
Number of days: {values["days"]}
Total cost: {values["total"]}
""")







while True:
    print("===== CAMPING MANAGEMENT =====")
    print()
    print()
    print("""1. Make a reservation
2. Cancel a reservation
3. View all reservations
4. Search reservation
5. Financial report
6. Exit
 """)

    




















