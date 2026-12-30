
print("\nChatBot: Hello! How can I help you?")

while True:

    # Accept query from student
    query = input("\nStudent: ").lower()

    if "hello" in query.split() or "hi" in query.split():
        print("ChatBot: Welcome to the College Library!")

    elif "timing" in query or "time" in query:
        print("ChatBot: Library timing is 9 AM to 5 PM.")

    elif "book" in query:
        print("ChatBot: Check book availability in the library catalogue.")

    elif "issue" in query:
        print("ChatBot: Visit the library with your ID card to issue a book.")

    elif "return" in query:
        print("ChatBot: Return your book at the library counter.")

    elif "membership" in query:
        print("ChatBot: Contact the library office for membership.")

    elif "fine" in query:
        print("ChatBot: Contact the librarian for late return fine details.")

    elif "bye" in query or "exit" in query:
        print("ChatBot: Thank you! Goodbye!")
        break

    else:
        print("ChatBot: Sorry, I didn't understand your query.")

print("\nChatBot session ended.")
