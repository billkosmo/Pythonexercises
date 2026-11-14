import math
# βιβλιοθηκη ή module ειναι ενα αρχειο Python 
# που εχει μεσα καποιες συναρτησεις ορισμενες και ετοιμες και εχουμε προσβαση σε αυτες απλα με το Import
# g = 4.6
# x = 3
# y = 5
# i = 7
#print(round(g))
#print(math.floor(g))
#print(math.ceil(g))
#print(abs(g)) abs == absolute η απολυτη τιμη 
#print(pow(g,2)) pow == power δυναμη 
#print(math.sqrt(g)) sqrt == square root τετραγωνικη ριζα
#print(max(g,x,y,i))
#print(min(g,x,y,i))

import random
# βιβλιοθηκη ή module ειναι ενα αρχειο Python 
# που εχει μεσα καποιες συναρτησεις ορισμενες και ετοιμες και εχουμε προσβαση σε αυτες απλα με το Import
x = random.randint(1,6) # integers
print(x)
y = random.random() *2  # floats
print(y)

list = ["rock","paper","scicors"]
z = random.choice(list)
print(z)

cards = [1,2,3,4,5,6,7,8,9,10,"j","Q","K","A"]
random.shuffle(cards)
for i in cards:
    print(i, end = " ")