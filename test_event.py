
# Technical Event Registration

def calculate_fee(category, participants):

    if category.lower() == "student":
        fee = 500

    elif category.lower() == "faculty":
        fee = 1000

    elif category.lower() == "industry":
        fee = 1500

    else:
        return 0

    total = fee * participants
    return total


def main():

    name = input("Enter participant name: ")
    category = input("Enter registration category: ")
    participants = int(input("Enter number of participants: "))

    total = calculate_fee(category, participants)

    if total == 0:
        print("Invalid registration category")

    else:
        print("\n--- Registration Details ---")
        print("Participant Name:", name)
        print("Registration Category:", category)
        print("Number of Participants:", participants)
        print("Total Registration Amount: Rs.", total)


if __name__ == "__main__":
    main()
