from textblob import TextBlob

while True:
    print("\n--- Sentiment Analyzer ---")
    print("1. Check Sentiment")
    print("2. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        text = input("Enter your sentence: ")

        analysis = TextBlob(text)

        if analysis.sentiment.polarity > 0:
            print("Positive")
        elif analysis.sentiment.polarity < 0:
            print("Negative")
        else:
            print("Neutral")

    elif choice == "2":
        print("Program ended")
        break

    else:
        print("Wrong choice, try again")