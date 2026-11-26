# text = "\nnigaaaaa"

# with open("text.txt","w") as file: # το "a" ειναι απο το append παει και βαζει το text μεσα στο file κατω απο τα επομενα 
#     file.write(text)               # ενω το "w" αν υπαρχει το file διαγραφει οτι ειναι γραμενο μεσα του και παει και βαζει οτι υπαρχει μεσα στο text
                                   # αν δεν υπαρχει το file τοτε δημιουργει ενα και βαζει οτι εχει μεσα η μεταβλητη που ειναι μεσα στις παρενθεσεις στο write (text)

# copyfile() αντιγραφει το περιεχομενο ενος φακελου και το μεταφερει σε ενα αλλο

# import shutil # ενα module το οποιο χρησιμοποιειται για διαφορους σκοπους που αφορουν τα αρχεια και τους φακελους

# shutil.copyfile("text.txt","copy.txt") # source , destination
import os
#print(os.listdir()) # Θα εμφανίσει όλα τα αρχεία και τους υποφακέλους του τρέχοντος directory.
#print(os.getcwd()) # Το getcwd() σημαίνει Get Current Working Directory.

source = "nigga.txt"
destination = "folder1\\niga.txt"

try:
    if os.path.exists(destination):
        print("already here")
    else:
        os.replace(source,destination)
        print(source+" Was moved")
except FileNotFoundError:
    print("We didnt found it")






