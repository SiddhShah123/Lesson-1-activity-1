from textblob import TextBlob

print("Welcome to the Spy Mission report")
name = input("Enter your name : ").strip() or "Undifined Agent Found!!!"
history =[]
print("Hello agent",name)
print("Enter a sentence how you feel after your mission.")
print("Other Commands are : (History/Reset/Exit/Help)")

while True :
    text = input(">>> ").strip()

    if text == "help":
        print("Hi i am a Spy Miision reporter. To see your polarity and sentiment just type a sentence. I hope this helped!!!")

    else:
        pass

    if not text:
        print("Please enter text!")

    elif text == "exit":
        print("Goodbye agent!",name)
        break
    elif text == "reset":
        print("History cleared")
        history.clear()
    elif text == "history":
        for i ,(sentence,polarity,sentiment) in enumerate(history,1):
            print(i,sentence,polarity,sentiment)

        if not history:
            print("No history found!!")
    else :
        polarity = TextBlob(text).sentiment.polarity

        if polarity > 0.25 :
            sentiment = "Positive :)"
        elif polarity < 0.25 :
            sentiment = "Negatve :("
        else :
            sentiment = "Neutral :/"

        history.append((text,round(polarity,2),sentiment))
        print(sentiment,"Polarity : ",round(polarity,2))