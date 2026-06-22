print("==Ai assistant==")

history = []

try :
    with open("chat_history.txt","r") as file:
        history = file.read().splitlines()
except FileNotFoundError:
    pass

responses = {
    "hello": "Hii",
    "how are you": "I am just Python code, but I am running",
    "what is your name": "My name is AI Terminal",
    "bye": "Goodbye!"
    }
def bot_reply(user_input,bot):
        history.append(f"you:{user_input}")
        history.append(f"Bot:{bot}")
        print(f"Bot:{bot}")
        with open ("chat_history.txt","w") as file:
            for message in history:
                file.write(message+"\n")
            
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
              /save
              """)
    elif user_input == "/history":
        if not history:
            print("Bot:No history found")
        else:
            for message in history:
                print(message)

    elif user_input == "/clear":
        history.clear()
        print("Bot:History cleared") 
    
    elif user_input == "/save":
        with open ("chat_history.txt","w") as file:
            for message in history:
                file.write(message + "\n")
        print("history is saved")

    elif user_input == "/stats":
        print(f"Messages in history:{len(history)}")

    elif user_input.lower() in responses :
        bot = responses[user_input.lower()]
        bot_reply(user_input, bot)
    else:
        bot = "Bot:i dont understand that yet"
        bot_reply(user_input,bot)
