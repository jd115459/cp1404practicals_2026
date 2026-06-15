"""
Menu Practise
"""

MENU = "(H)ello\n(G)oodbye\n(Q)uit"
get_name = input("Enter Your Name: ")
print(MENU)
choice = input(">>> ").upper()
while choice != "Q":
    if choice == "H":
        print(f"hello {get_name}")
    elif choice == "G":
        print(f"goodbye {get_name}")
    else:
        print("Invalid Message")
    print(MENU)
    choice = input(">>> ").upper()
print("Finished.")





