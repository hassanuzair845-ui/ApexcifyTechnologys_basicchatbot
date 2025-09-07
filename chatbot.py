
def welcome():
    print("Hello! I'm ChatSimple. Type 'bye' or 'exit' to quit.")

def chatbot_response(user_input):
    user_input = user_input.lower()

    if user_input in ["hello"]:
        return "Hi"
 
    elif user_input in ['how are you', 'how are you doing']:
        return "I'm fine! Thanks."


    elif user_input in ['bye']:
        return "Goodbye!."

   

def run_chatbot():
    welcome()
    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)
        print("Bot:", response)
        if user_input.lower() in ['bye', 'exit']:
            break
run_chatbot()
