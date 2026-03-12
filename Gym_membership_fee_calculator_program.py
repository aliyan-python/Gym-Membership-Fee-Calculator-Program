# Gym Membership Fee Calculator
# Objective: Calculate total gym fees based on membership type and duration.

def get_membership_type():
    print("Membership Types")
    print("1. Basic - 1500 Per Month")
    print("2. Standard - 5000 Per Month")
    print("3. Premium - 10000 Per Month")
    choice = int(input("Enter Membership Type(1-3):"))
    return choice


def get_duration():
    month = int(input("Enter Number Of Months:"))
    return month


def calculate_fee(choice, month):
    if choice == 1:
        rate = 1500

    elif choice == 2:
        rate = 5000

    elif choice == 3:
        rate = 10000

    total = rate * month
    return total


def show_fee(total):
    if total > 0:
        print("Total Gym Fee:", total)


def main():
    choice = get_membership_type()
    month = get_duration()
    total = calculate_fee(choice, month)
    show_fee(total)


main()
