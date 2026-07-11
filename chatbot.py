
# Simple Rule-Based Chatbot
# This program responds to basic user inputs using if-else conditions

def get_response(user_input):
    # converting input to lowercase so matching becomes easy
    user_input = user_input.lower().strip()

    # checking user input and returning appropriate response
    if user_input == "hello":
        return "Hi! How can I help you?"
    
    elif user_input == "how are you":
        return "I'm fine, thanks! What about you?"
    
    elif user_input == "bye":
        return "Goodbye! Have a nice day."
    
    else:
        return "Sorry, I didn't understand that."



def start_chatbot():
    # starting message
    print("Chatbot is active. You can start chatting now (type 'bye' to exit)\n")

    while True:
        # taking user input
        user_input = input("You: ")

        # getting response from function
        response = get_response(user_input)
        print("Bot:", response)

        # stopping condition
        if user_input.lower().strip() == "bye":
            break


# calling the chatbot function to start program
start_chatbot()