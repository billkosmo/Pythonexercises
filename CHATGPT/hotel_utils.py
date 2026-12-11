rooms = {
    101: {"type": "Single", "price": 45, "available": True},
    102: {"type": "Double", "price": 70, "available": True},
    103: {"type": "Suite", "price": 120, "available": True},
    104: {"type": "Double", "price": 70, "available": True},
    105: {"type": "Single", "price": 45, "available": True}
}

reservations = {}
import random


def view_rooms():
    for i in rooms.keys():
        if rooms[i]["available"] == False:
            continue
        else:
            print(f"Room number: {i}")
            print(f"Type: {rooms[i]["type"]}")
            print(f"Price: {rooms[i]["price"]}")
            print("-"*30)
            


def book_room():
    name = input("Name: ")
    try:
        rnumb = int(input("Room number: "))
        if rnumb in rooms:
            days = int(input("Days: "))
            if days > 0:
                if rooms[rnumb]["available"] == True:
                    print("Available")
                    tcost = rooms[rnumb]["price"] * days
                    resrv_number = random.randint(10000,99999)
                    while resrv_number in reservations:
                        resrv_number = random.randint(10000,99999)
                    print(f"Your reservation number is: {resrv_number}\n")
                    reservations[resrv_number] = {}
                    reservations[resrv_number]["name"] = name
                    reservations[resrv_number]["Room number"] = rnumb
                    reservations[resrv_number]["Days"] = days
                    reservations[resrv_number]["Total"] = tcost
                    rooms[rnumb]["available"] = False
                    print("Reservation completed\n")
                    with open("history.txt","a") as file:
                        file.write(f"BOOKING | ID: {resrv_number} | Room: {rnumb} | Total: {tcost}\n")
                else:
                    print("Not available")
            else:
                print("Unvalid number")
        else:
            print("The rooms does not exists")
    except ValueError:
        print("Only numbers!")



def view_reservations():
    if len(reservations) == 0:
        print("No reservations")
    else:
        for key , value in reservations.items():
            print(f"Reservation number: {key}")
            print(f"Name: {value["name"]}")
            print(f"Room number: {value["Room number"]}")
            print(f"Nights: {value["Days"]}")
            print(f"Total {value["Total"]}")
            print("-"* 30)




def  cancel_reservation():
    try:
        resrv_number = int(input("Reservation Number: "))
        if resrv_number not in reservations:
            print("Not valid number")
        else:
         roomid =  reservations[resrv_number]["Room number"]
         rooms[roomid]["available"] = True
         del reservations[resrv_number] 
         print("Cancelation completed")
         with open("history.txt","a") as file:
            file.write(f"CANCELED | ID: {resrv_number} | Room {roomid}\n")
    except ValueError:
        print("Only numbers!")



def statistics():
    print(f"Total rooms: {len(rooms)}\n")
    avrooms = 0
    for i in rooms:
        if rooms[i]["available"] == True:
            avrooms += 1
    print(f"Available rooms: {avrooms}\n")
    print(f"Active reservations: {len(reservations)}\n")
    revenue = 0
    for i in reservations:
        revenue += reservations[i]["Total"]
    print(f"Expected revenue: {revenue}")
    print(f"Occupancy rate: {(len(rooms)-avrooms)/len(rooms)*100}%")