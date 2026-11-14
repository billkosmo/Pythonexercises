# ASKHSH 1

# import random   #Αναλογία: Σκέψου το σαν μια συνταγή μαγειρικής. Τα import είναι τα υλικά σου. Πρέπει να τα αναφέρεις όλα στην αρχή της συνταγής, ώστε να ξέρεις τι πρέπει να έχεις στον πάγκο σου προτού ξεκινήσεις να μαγειρεύεις (να εκτελείς τον κώδικα).
 
# def play_game(randnum):
#     total = 0
#     while True:
        
#         numb = int(input("give me a number: "))
#         if 1 <= numb <= 100:
#          total +=1
#          if numb < randnum:
#             print("Too low!")
#          elif numb > randnum:
#             print("Too high!")
#          elif numb == randnum:
#             print(f"You got it! with {total} tryes")
#             break
#         if total == 7:
#          print("Game over! You reached the maximum attempts.")
#          break
    
#     return total









# randnum = random.randint(1,100)
# name = input("Give me your name: ")
# tryes = play_game(randnum)
# print(f"Συνολικες προσπαθειες για τον/την{name}: {tryes}")

# ASKHSH 2
# students = {
#      "Nikos": [8, 7, 9],
#      "Maria": [6, 8, 10],
#      "John": [4, 5, 6]
#  }

# def add_student():
#  name = input("Give me a name:")
#  if name in students:
#   print("You already exist")
#  else:
#   students[name] = []








# def add_grade():
#  name = input("Give me a name:")
#  if name not in students:
#   print("No student here")
#  else:
#   grade = int(input("Give me a grade:"))
#   if grade in range(0,10):
#    students[name].append(grade)
#   else:
#    print("Not valid grade!")


# def student_grade():
#  name = input("Give me a name:")
#  if name not in students:
#   return print("no grades")
#  else:
#   for i in students[name]:
#    print(i)
  

# def student_average():
#  name = input("Give me a name:")
#  if name in students:
#   total = 0
#   for i in students[name]:
#    total += i
#   average = total / len(students[name])
#   return average
#  else:
#   return "No student found"






  
   

    













# while True:

 
#  print(""" 1 Add student  
#  2 Add grade  
#  3 Show student grades 
#  4 Calculate student average 
#  5 Show all students 
#  6 Show top student"""  
#  )
#  opt = int(input("Give me an option: "))
#  if opt == 1:
#   add_student()

#  elif opt == 2:
#   add_grade()
#  elif opt == 3:
#   student_grade()
#  elif opt == 4:
#   print(student_average())
#  elif opt == 7:
#    print("Logout")

#  else:
#   print("Invalid Option!")

#ASKHSEIS MINI *,**

# def calculate_sum(*args): # * κανουμε PACKING μαζευουμε οσους αριθμους θελουμε και τους βαζουμε μεσα σε ενα κουτι
#     return sum(args)     #  χωρις * γιατι δε θελουμε να κανει unpacking δλδ να βγαλει τον καθε αριθμο σαν μεμονομενο ορισμα(παραμετρο) χωρις το * η sum() βλεπει το args σαν ενα ενιαιο ορισμα ενα tuple    


# print(calculate_sum(1,2)) 

#ΑΣΚΗΣΗ 2 
# def analyze_numbers(*args):
#  if len(args) == 0:
#   print("No arguments found!")
#  else:
#   num = len(args)
#   maxim = max(args)
#   minim = min(args)
#   mo = sum(args)/len(args)
#   print(f"Numbers: {num}")
#   print(f"Max: {maxim}")
#   print(f"Min: {minim}")
#   print(f"Average: {mo}")


# analyze_numbers(3,7,8)

# # ΜΕ RETURN

# def analyze_numbers(*args):
#     if len(args) == 0:
#         return "No arguments found!"

#     num = len(args)
#     maxim = max(args)
#     minim = min(args)
#     mo = sum(args) / len(args)

#     return num, maxim, minim, mo


# result = analyze_numbers(10, 20, 30, 40, 50)

# print(f"Numbers: {result[0]}")
# print(f"Max: {result[1]}")
# print(f"Min: {result[2]}")
# print(f"Average: {result[3]}")

#ΑΣΚΗΣΗ 3

# def student_info(**kwargs):
#     for key,values in kwargs.items():
#         print(f"-{key}: {values}")
#     print(f"Total information: {len(kwargs)}")

        

# student_info(name="Bill",age="18",university="aueb",department="Managmnet Science")

#ΑΣΚΗΣΗ 4

# def find_student_info(**kwargs):
        
#         if "age" in kwargs:
#          print(f"Age: {kwargs["age"]}")
#         else:
#          print("Age not found!")    
#         for key,value in kwargs.items():
#             if key != "age":
#              print(f"{key}: {value}")
        
# find_student_info(name="Bill", age =18 , university="AUEB")
        
    
# def find_student_info(**kwargs):
#     if "age" not in kwargs:
#        for key, value in kwargs.items():
#          if key == "name":
#           print(f"{key}: {value}")
#           print("Age not found!")
#          else:
#             print(f"{key}: {value}")
#     else:
#        for key,value in kwargs.items():
#           print(f"{key}: {value}")

    


# find_student_info(name="Bill",  university="AUEB") 

#ASKHSH 5

# def student_report(*grades, **kwargs):
#     if "name" in kwargs:
#         print(f"Name: {kwargs["name"]}")
#     else:
#         print("Name not found!")
#     print(f"University: {kwargs["university"]}")
#     print()
#     print()
#     if len(grades) == 0:
#         print("No grades found!")
#     else:
#      print("Grades:",end=" ")
#      for i in grades:
#         print( i, end= ",")
#      print()
#      print(f"Total courses: {len(grades)}")
     
#      return sum(grades)/len(grades)



# x = student_report(8, 7, 9, 10, 6, name="Bill", university="AUEB")
# print(f"Average Grade: {x}")

#ASKHSH 6
# books = {
#     "Python Basics": 3,
#     "Clean Code": 2,
#     "Atomic Habits": 1,
#     "Rich Dad Poor Dad": 0
# }

# borrowed_books = 0
# for i in range(3):
#     name = input("Enter book name: ")
#     if name in books:
#         if books[name] > 0:
#             books[name] -= 1
#             print("Book borrowed successfully!")
#             borrowed_books += 1
#         else:
#             print("Book unavailable!")
#     else:
#         print("Book not found!")  
       
#     print()      

# print()
# print("Remaining books:")
# print()
# for key,value in books.items():
#     print(f"{key}: {value}")

# print()
# print(f"Total borrowed books: {borrowed_books}")

# ASKHSH 7
students = {}

def add_student():
    ID = int(input("Give me your ID:"))
    if ID in students:
        print("Student already exists!")
    else:
        students[ID] = {}
        name = input("Give me name: ")
        age = int(input("Give me age: "))
        uni = input("Give me a university: ")
        students[ID]["Name"] = name
        students[ID]["Age"] = age
        students[ID]["University"] = uni
        students[ID]["Grades"] = []
        print("Student added successfully!")



def view_student():
    if not students: # αν δεν εχει στοιχεια το λεξικο περνει αυτοματ την τιμη False αλλιως True
        print("No students found!")
    else:
        for i,value in students.items():
            print(f"ID: {i}")
            print(f"Name: {value["Name"]}")
            print(f"Age: {value["Age"]}")
            print(f"University: {value["University"]}")
            print(f"Grades: {value["Grades"]}")
            print()



def search_student():
    stuid = int(input("Give an ID: "))
    if stuid in students:
        value = students[stuid]
        print(f"ID: {stuid}")
        print(f"Name: {value["Name"]}")
        print(f"Age: {value["Age"]}")
        print(f"University: {value["University"]}")
        print(f"Grades: {value["Grades"]}")
    else:
        print("Student not found!")



def add_grades():
    stuid = int(input("Give an ID: "))
    if stuid in students:
        numb = int(input("Give me number:"))
        students[stuid]["Grades"].append(numb)
    else:
        print("Student not found!")





def student_report():
    stuid = int(input('Give me your ID:'))
    if stuid in students:
        print(f'Name: {students[stuid]["Name"]}')
        print(f'University: {students[stuid]["University"]}')
        if len(students[stuid]["Grades"]) > 0:
          print("Grades: ", end="") 
          for i in students[stuid]["Grades"]:
           print(i, end =", ")
          print()
          print(f"Total course: {len(students[stuid]["Grades"])}")
          average = sum(students[stuid]["Grades"])/len(students[stuid]["Grades"])
          print(f"Average Grade: {average}")
        else:
            print("No grades found!")




def delete_student(): 
     stuid = int(input('Give me your ID:'))
     if stuid in students:
         del students[stuid]
     else:
         print("Student not found!")
         







while True:
    print("""===== STUDENT MANAGEMENT SYSTEM =====

1. Add student
2. View all students
3. Search student
4. Add grades
5. Student report
6. Delete student
7. Exit""")
    opt = int(input("Choose an option: "))
    if opt == 1:
        add_student()
    elif opt == 2:
        view_student()
        print()
    elif opt == 3:
        search_student()
    elif opt == 4:
        add_grades()
    elif opt == 5:
        student_report()
    elif opt == 6:
        delete_student()
    elif opt == 7:
        print("GoodBye!")
        break
    else:
        print("Invalid Option!")














