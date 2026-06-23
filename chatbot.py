def chatbot_response(user_message):
    user_message = user_message.lower()

    # Rule 1: Greetings
    if "hello" in user_message or "hi" in user_message or "hey" in user_message:
        return "Hello! I am your CodeAlpha Assistant. How can I help you today? 😊"
    
    # Rule 2: Well-being / Status[cite: 4]
    elif "how are you" in user_message or "doing" in user_message:
        return "I am doing great, thank you for asking! I am ready to assist you with your internship details. ✨"
    
    # Rule 3: General Internship Details
    elif "internship" in user_message or "about codealpha" in user_message:
        return "This is the Python Programming Internship by CodeAlpha, scheduled from July 1st to July 30th, 2026! 🚀"
    
    # Rule 4: Deadlines & Submission Dates[cite: 3]
    elif "deadline" in user_message or "last date" in user_message or "submit" in user_message:
        return "The task submission form will open on July 1st, 2026. The final deadline to submit your tasks is July 30th, 2026! 🗓️"
    
    # Rule 5: Certification & LOR[cite: 3]
    elif "certificate" in user_message or "lor" in user_message:
        return "Upon successful task completion and evaluation, your Certificate and LOR will be issued on August 1st, 2026! 🎓"
    
    # Rule 6: Task Requirement[cite: 4]
    elif "task" in user_message or "requirement" in user_message:
        return "To qualify for the certificate, you must complete a minimum of 2 or 3 tasks out of the assigned 4 tasks. 📝"
    
    # Rule 7: Exit command[cite: 4]
    elif "bye" in user_message or "exit" in user_message:
        return "Goodbye! Thank you for chatting. Have a productive day ahead! 👋"
    
    # Default Professional Response
    else:
        return "I am sorry, I did not quite catch that. You can ask me about 'tasks', 'deadlines', 'certificate', or say 'hi'. 🤔"


# ==========================================================
# Main Program Loop
# ==========================================================
print("Chatbot: Hello! I am online. Type 'bye' or 'exit' to end the chat.")

while True:
    user_input = input("You: ")
    
    # Skip empty lines if user just presses enter
    if not user_input.strip():
        continue
        
    reply = chatbot_response(user_input)
    print("Chatbot:", reply)
    
    if "bye" in user_input.lower() or "exit" in user_input.lower():
        break