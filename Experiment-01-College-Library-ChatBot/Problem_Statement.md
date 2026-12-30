# Experiment 01: College Library ChatBot

## 🎯 Aim

To develop an elementary ChatBot for college library customer interaction using pattern matching and rule-based logic in Python.

## 📌 Problem Statement

Develop a simple College Library ChatBot that interacts with students and provides information about common library-related queries.

The chatbot should understand basic student queries by identifying specific keywords and respond with suitable predefined messages. It should provide information about library timings, book availability, book issuing and returning procedures, membership, and fines.

The chatbot should continue interacting with the student until the student enters **"bye"** or **"exit"**.

## 🎯 Objectives

- To understand the basic working of an elementary chatbot.
- To implement pattern matching using Python.
- To apply rule-based logic using conditional statements.
- To accept and process user queries.
- To provide appropriate responses based on keywords.
- To use a loop for continuous interaction.

## 🛠️ Technologies Used

| Component | Description |
|---|---|
| Programming Language | Python |
| IDE | Spyder |
| Concepts | Pattern Matching and Rule-Based Logic |
| Functions | `input()`, `print()`, `lower()`, `split()` |
| Control Statements | `if`, `elif`, `else`, `while`, `break` |

## ⚙️ Working of the ChatBot

The College Library ChatBot works using predefined keywords and rule-based responses.

1. The chatbot displays a welcome message.
2. It asks the student to enter a query.
3. The entered query is converted into lowercase.
4. The chatbot checks the query for predefined keywords.
5. Based on the matched keyword, it displays an appropriate response.
6. If no keyword matches, it displays a default message.
7. The chatbot continues interacting until the student enters "bye" or "exit".
8. Finally, it displays a goodbye message and terminates.

## 🔄 Algorithm

1. Start the program.
2. Display a welcome message.
3. Accept a query from the student.
4. Convert the query into lowercase.
5. Check whether the query contains "hello" or "hi". If matched, display a welcome response.
6. Check for "timing" or "time" and display library timings.
7. Check for "book" and display book availability information.
8. Check for "issue" and display the book issuing procedure.
9. Check for "return" and display the book returning procedure.
10. Check for "membership" and display membership information.
11. Check for "fine" and display fine-related information.
12. If the query contains "bye" or "exit", display a goodbye message and terminate the program.
13. If no keyword matches, display a default response.
14. Repeat the process using a `while` loop.
15. Stop.

## 💬 Sample Input and Output

| Student Query | ChatBot Response |
|---|---|
| hello | Welcome to the College Library! |
| library timing | Library timing is 9 AM to 5 PM. |
| book availability | Check book availability in the library catalogue. |
| issue book | Visit the library counter with your ID card to issue a book. |
| return book | Return your borrowed book at the library counter. |
| membership | Contact the library office for membership. |
| fine | Contact the librarian for late return fine details. |
| bye | Thank you! Goodbye! |

## 🧠 Concepts Used

### 1. Pattern Matching
The chatbot searches for predefined keywords in the student's query to identify the type of question.

### 2. Rule-Based Logic
The chatbot uses predefined conditions to select an appropriate response for each keyword.

### 3. Conditional Statements
`if`, `elif`, and `else` statements are used to check different conditions and generate responses.

### 4. While Loop
A `while` loop allows the chatbot to interact continuously with the student.

### 5. String Functions
The `lower()` function converts the query into lowercase to make keyword matching easier.

## ✅ Expected Result

The College Library ChatBot successfully interacts with students and provides predefined responses to common library-related queries using pattern matching and rule-based logic.

## 🏁 Conclusion

Thus, an elementary College Library ChatBot was developed successfully using Python. The chatbot demonstrates basic pattern matching, rule-based logic, conditional statements, and continuous user interaction.
