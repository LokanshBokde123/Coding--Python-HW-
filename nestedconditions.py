# Holiday Activity Planner
 
print("====================================")
print("    Welcome to Holiday Planner!     ")
print("====================================")
print()
 
print("Step 1: Pick Your Holiday Type")
print("  1 - Beach Holiday")
print("  2 - Mountain Holiday")
print()
 
choice = int(input("Enter 1 Or 2: "))
print()
 
if choice == 1:

    # Nested if-else - runs only when choice is 1
    print("Step 2: Pick Your Beach Activity")
    print("  1 - Swimming")
    print("  2 - Sandcastle Building")
    print()
 
    beach_activity = int(input("Enter 1 Or 2: "))
    print()
 
    if beach_activity == 1:
        print("You picked  : Swimming")
        print("Best time   : Morning")
        print("Remember    : Carry Sunscreen And Water")
    else:
        print("You picked  : Sandcastle Building")
        print("Best time   : Evening")
        print("Remember    : Carry A Bucket And Spade")
 
elif choice == 2:
   
    # Nested if-else - runs only when choice is 2
    print("Step 2: Pick Your Mountain Activity")
    print("  1 - Hiking")
    print("  2 - Camping")
    print()
 
    mountain_activity = int(input("Enter 1 Or 2: "))
    print()
 
    if mountain_activity == 1:
        print("You picked  : Hiking")
        print("Best for    : Exploring Trails")
        print("Remember    : Wear Comfortable Shoes")
    else:
        print("You picked  : Camping")
        print("Best for    : Staying Close To Nature")
        print("Remember    : Carry A Tent And Flashlight")
 
else:
    print("That Was Not A Valid Choice.")
    print("Please Enter 1 For Beach Holiday Or 2 For Mountain Holiday.")
 
print()
print("===================================")
print("    Your Holiday Plan Is Ready!     ")
print("         Enjoy Your Trip!                ")
print("===================================")