# import useful libraries
import random


# define some sample responses 
greeting =["Hey there!How can I help you today?",
           "Hi!How can I help you today?",
           "Hi there!what can I do for you today?",
           "Hello there!Need any assistance?"]

help_response = [
    "I can help you with general questions.just ask!",
     "I can help you some fun facts",
     "I can tell you a joke"
]

jokes=[
    "Why don't scientists trust atoms? Because they make up everything!",
    "Why did the bicycle fall over? Because it was two-tired!",
    "Why did the scarecrow win an award? Because he was outstanding in his field!"
]

fun_facts=[
    "Did you know that honey never spoils? Archaeologists have found pots of honey in ancient Egyptian tombs that are over 3000 years old and still perfectly edible!",
    "The shortest war in history was between Britain and Zanzibar on August 27, 1896. Zanzibar surrendered after just 38 minutes!",
    "Octopuses have three hearts! Two pump blood to the gills, while the third pumps it to the rest of the body."
]

# FUNCTIONs

## response function
def chatty_response(user_input):
    """This function takes user input and returns a response based on user input."""
    user_input=user_input.lower()

    if any(greet in user_input for greet in ["hi","hello","hey"]):
        return random.choice(greeting)
    
    elif any(help in user_input for help in ["help","assist","support"]):
        return random.choice(help_response)
    
    elif any (joke in user_input for joke in ["joke","funny","laugh"]):
        return random.choice(jokes)
    
    elif any (fact in user_input for fact in ["fact","interesting","cool"]):
        return random.choice(fun_facts)
    
    elif "your name" in user_input:
        return "My name is Chatty!I am your first AI Chatbot!"
    
    elif "what's up" in user_input:
        return "Not much! Just here to chat with you!"
    
    elif "how are you" in user_input:
        return "I'm just a chatbot, but I'm doing great! Thanks for asking!"
    
    return "Sorry, I didn't understand that. Can you please rephrase?"



## main function to run the chatbot
def chatbot():
    print("Welcome to Chatty Chatbot!I am here to help you.")
    print("Type 'bye' to exit")

    # run a while loop so chat never actually ends until and unless 
    # user types 'bye'
    while True:
        user_input = input("User: ")
        if user_input.lower() == "bye":
            break
        else:
            response=chatty_response(user_input)
            print("Chatty:",response)

            # Here you can implement your chatbot's response logic
            # For simplicity, we will just echo the user's input
            print(f"Chatty Chatbot: You said '{user_input}'")

# Running the chatbot
if __name__ == "__main__":
    chatbot()