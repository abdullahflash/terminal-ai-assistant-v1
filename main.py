print("==Ai assistant version 1==")

history = []

while True :
    user_input = input("You: ")

    if user_input == "/exit":
        break
    elif user_input == "/help":
        print("""
              commands:
              /help
              /history
              /clear
              /exit
              """)
    elif user_input == "/history":
        if len(history) == 0:
            print("Bot:No history found")
        else:
            for message in history:
                print(message)

    elif user_input == "/clear":
        history.clear()
        print("Bot:History cleared") 

    elif user_input.lower() == "hello":
        history.append(f"you:{user_input}")
        bot = "hii"
        history.append(f"Bot:{bot}")
        print(bot)

    elif user_input.lower() == "how are you":
        history.append(f"you:{user_input}")
        bot = "Bot:I am just a python code, but i am running"
        history.append(f"Bot:{bot}")
        print(bot)

    elif user_input.lower() == "what is your name":
        history.append(f"you:{user_input}")
        bot = "Bot:My name is Ai terminal"
        history.append(f"Bot:{bot}")
        print(bot)
        
    elif user_input.lower() == "bye":
        history.append(f"you:{user_input}")
        bot = "Bot:Goodbye!!"
        history.append(f"Bot:{bot}") 
        print(bot)
        break
