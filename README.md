# Basic Chatbot

A simple, interactive, rule-based chatbot built in Python. This project demonstrates foundational programming concepts such as conditional statements (`if-elif-else`), functions, loops, and user input/output.

## Features

- **Predefined Rules**: Responds dynamically to common prompts:
  - `"hello"` -> `"hi!"`
  - `"how are you"` -> `"I am fine, thanks!"`
  - `"bye"` -> `"goodbye!"`
- **Input Normalization**: Strips leading/trailing whitespaces and converts input to lowercase to ensure robust matching.
- **Graceful Exit**: Ends the conversation loop cleanly when the user inputs `"bye"`.
- **Keyboard Interrupt Handling**: Exits gracefully on `Ctrl+C`.

## Getting Started

### Prerequisites

- Python 3.x installed on your system.

### How to Run

1. Clone or download this repository.
2. Open a terminal or command prompt in the project directory.
3. Run the script:
   ```bash
   python chatbot.py
   ```

## Usage Example

```text
Chatbot: Hello! I am a simple rule-based chatbot. (Type 'bye' to exit)
You: hello
Chatbot: hi!
You: how are you
Chatbot: I am fine, thanks!
You: bye
Chatbot: goodbye!
```

## License

This project is open-source and available under the [MIT License](LICENSE).
