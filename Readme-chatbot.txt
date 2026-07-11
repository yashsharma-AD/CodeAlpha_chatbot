# Basic Chatbot

## Introduction

This project is a simple text-based chatbot developed using Python. It communicates with users by accepting text input and providing predefined responses based on specific keywords. The project is intended for beginners who want to understand the fundamentals of chatbot development using basic Python programming.

## Project Objective

The purpose of this project is to:

* Create a basic conversational chatbot.
* Learn how to receive and process user input.
* Practice implementing decision-making using conditional statements.

## Working Process

The chatbot operates in the following way:

1. The program starts by displaying a welcome message.
2. It continuously waits for user input.
3. The entered text is converted to lowercase to make the comparison case-insensitive.
4. The chatbot checks the user's message and responds accordingly:

   * If the user enters **"hello"**, it displays a greeting.
   * If the input is **"how are you"**, it returns a friendly reply.
   * If the user types **"bye"**, the chatbot ends the conversation.
   * Any other input receives a default response indicating that the message was not understood.
5. The conversation continues until the user enters **"bye"**.

## Python Concepts Applied

* Conditional statements (`if`, `elif`, `else`)
* Functions
* `while` loop
* `input()` and `print()` functions
* String methods such as `lower()` and `strip()`

## Running the Project

### Step 1

Ensure that Python is installed on your computer.

### Step 2

Open the project folder in a terminal or command prompt.

### Step 3

Run the following command:

```bash
python chatbot.py
```

## Example Output

```text
You: hello
Bot: Hi! How can I help you?

You: how are you
Bot: I'm fine, thanks! What about you?

You: random text
Bot: Sorry, I couldn't understand your message.

You: bye
Bot: Goodbye! Have a great day.
```

## Project Folder Structure

```text
CodeAlpha_Chatbot
│── chatbot.py
│── README.md
│── screenshots
    ├── exit.png
    ├── hello.png
    ├── how_are_you.png
    └── start.png
```

## Summary

This chatbot project introduces the basic concepts required to build a simple conversational application in Python. It provides hands-on experience with loops, conditions, functions, and user interaction, making it an excellent project for beginners learning Python.
