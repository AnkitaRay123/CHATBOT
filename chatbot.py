def get_response(user_input: str) -> str:
    """
    Returns a predefined response based on the user's input.
    Uses basic if-elif-else logic.
    """
    # Normalize input: remove leading/trailing whitespace and convert to lowercase
    processed_input = user_input.strip().lower()

    if processed_input == "hello":
        return "hi!"
    elif processed_input == "how are you":
        return "I am fine, thanks!"
    elif processed_input == "bye":
        return "goodbye!"
    else:
        return "I'm sorry, I didn't quite get that. Try saying 'hello', 'how are you', or 'bye'."

def main():
    """
    Main loop to run the chatbot conversation.
    """
    print("Chatbot: Hello! I am a simple rule-based chatbot. (Type 'bye' to exit)")
    
    while True:
        try:
            # Get input from the user
            user_input = input("You: ")
            
            # Get the chatbot's response
            response = get_response(user_input)
            
            # Print the response
            print(f"Chatbot: {response}")
            
            # If the user says "bye", we exit the loop
            if user_input.strip().lower() == "bye":
                break
                
        except (KeyboardInterrupt, EOFError):
            print("\nChatbot: goodbye!")
            break

if __name__ == "__main__":
    main()
