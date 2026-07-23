#Aliah's Interactive Library Kiosk#

def check_borrowing(overdue_books, status):
    if overdue_books == "yes" and status == "suspended":
        return "Not allowed: You have overdue books and your account is suspended"
    elif overdue_books == "yes":
        return "Not allowed: overdue books"
    elif status == "suspended":
        return "Not allowed: suspended account"
    else:
        return"Borrowing allowed"

allowed_students = 0

while True:
    name = input("Enter Student Name (type Exit to Quit): ")
    if name.lower() == "exit":
        break
    overdue_books = input("Do you have overdue books? (Yes or No): ").lower()
    status = input("Enter borrower status (Active or Suspended): ").lower()
    books = int(input("How many books do you want to borrow?: "))
    result = check_borrowing(overdue_books, status)

    print(result)
    if result == "Borrowing allowed":
        if books == 0:
            print("You've entered '0'. That means you don't want to borrow any books.")
            continue
        elif books < 0:
            print("Error: Number of books cannot be negative.")
        elif books > 3:
            print("Oops!")
            print("You are allowed to borrow only 3 books.")
            allowed_students += 1
        else:
            print(f"You may borrow {books} book(s).")
            allowed_students += 1

    print("-" * 50)
print("Library kiosk session ended.")
print("Total students allowed to borrow:", allowed_students)

#6.) using a .lower() method to convert the input to lowercase ensures that 
# the program can handle user input in eny letter cases. By using this method,even user use 
# Uppercases or lowercase input, the program cant cause an error

#7.) the rules says that regardless of their status, even they are active or suspended. they need to follow the rules
# that if they have overdue books they need to return it to borrow another books. that mean the overdue book is the priority.

#8.) No, it must be an Error Borrowing books '0' is that mean you dont want to borrow any books
#  and also the negative numbers is invalid input. 

