import random

destinations = {"beaches" :["Bali","Maldives","Phuket"],"mountains" : ["Swiss Alps","Pocky Mountains","Himalayas"],"cities" :["Tokyo","Paris","New York"]}

Jokes = ["Why didn't programmers like nature ? Too Many Bugs!","Why did the computer go to the doctor ? It had a virus!"]

def recommend():
    choice = input("Beaches , Mountains , or Cities? ").lower()

    if choice in destinations:
        place = random.choice(destinations[choice])
        print("How about ",place, "?")
        answer = input("Do you like this destination? yes/no : ").lower()

        if answer == "yes":
            print("Enjoy your trip to",place,"!")

        else :
            print("Let's try again!")
            recommend()

    else:
        print("Invalid choice . Try again!")
        recommend()
def packing():
    place = input("Where are you going? ")
    days = input("How many days? ")

    print("Packing trips for ",days,"days in",place)
    print("- Pack comfortable clothes")
    print("- Bring chargers")
    print("- Check the weather")

def joke():
    print(random.choice(Jokes))

def chat():
    name = input("Enter your name : ")
    print("Hello",name,"!. Welcome to the travel bot.")

    print("\n I can help you with : ")
    print("- months and seasons")
    print("- recommendations")
    print("- Packing tips")
    print("- Jokes")
    print(" Type 'bye' to exit.")

    while True:
        msg = input("\nYou :").lower()
        if "recommend" in msg:
            recommend()
        elif "months and seasons" in msg:
            print("Winter = December to February, Spring = March to May, Summer = June to August, Autum = September to November")
        elif "pack" in msg:
            packing()
        elif "joke" in msg:
            joke()
        elif "help" in msg:
            print("I can suggest places , give packing tips , and tell jokes.")
        elif "bye" in msg:
            print("Save travels! Bye!")
            break
        else:
            print("Sorry. I didn't understand that.")

chat()