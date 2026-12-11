from textblob import TextBlob

print("Welcome to the Sentiment Spy")
name = input("Enter your name : ").strip() or "Mystery Agent"
history =[]
print("Hello agent",name)
print("Enter a sentence (History/Reset/Exit)")

while True :
    text = input(">>").strip()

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