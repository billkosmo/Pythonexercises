# EXCEPTIONS
# try:
#  numerator = int(input("number1:"))
#  denominator = int(input("number2: "))
#  result = numerator/denominator

# except ZeroDivisionError as error: # συγκεκριμενο λαθος μονο με διαιρεση με το μηδεν 
#   print(error)
#   print("Cant divide with 0")
# except ValueError as error: # error που εμφανίζεται όταν δίνουμε σε μια συνάρτηση μια τιμή με σωστό τύπο δεδομένων, αλλά μη αποδεκτή μορφή ή περιεχόμενο.
#    print(error)
#    print("Give me number")
# except Exception as error:   # στο τελος των errors
#   print(error)
#   print("wrong")  # Το as ουσιαστικα βαζει το συγκεκριμενο error σε μια μεταβλητη ωστε να το εμφανιζει και στο terminal να λεει το λαθος
# else:
#   print(result) # το else εκτελειτε οταν δεν υπαρχει καποιο error
# finally:
#   print("i am getting printed every time") # τοfinally εμφανιζεται παντα και αν υπαρχει error και αν δεν υπαρχει

try:
 with open("text.tt") as file: # το with open ανοιγει αρχεια και το as μεταονομαζει το αρχειο αυτο ωστε να το χρησιμοποιησουμε στον κωδικα, επισης ανοιγει και μετα και το κλεινει το αρχειο
    print(file.read()) #το read() εμφανιζει το περιεχομενο του αρχειου
 print(file.closed) # ελενχει αν εχει κλεισει το αρχειο 
except FileNotFoundError:  
  print("did not found") 
                     