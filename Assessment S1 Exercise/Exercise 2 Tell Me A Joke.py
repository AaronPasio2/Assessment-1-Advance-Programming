import random
import os

def load_jokes(filename="randomJoke.txt"):
    """Load jokes from a text file. Each line contains a setup and punchline separated by '?'"""
    jokes = []
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                if "?" in line:
                    setup, punchline = line.strip().split("?", 1)
                    jokes.append((setup.strip() + "?", punchline.strip()))
    return jokes

def tell_joke(jokes):
    """Select and tell a random joke."""
    setup, punchline = random.choice(jokes)
    print("\n🔈 Alexa: Here's something to make you smile!")
    print(f"\n🎤 {setup}")
    input("\n(Press ENTER to hear the punchline...) ")
    print(f"😂 {punchline}")

def main():
    jokes = load_jokes()
    if not jokes:
        print("⚠️ No jokes found!")
        return

    print("🤗  Welcome to Alexa’s Joke!  🤗")
    print("I’m here to brighten your day with a random joke .")
    print("Simply type: 'Alexa tell me a joke' to hear one.")
    print("When you're ready to leave, type 'quit', 'exit', or 'bye'.\n")

    while True:
        user = input("You: ").lower().strip()
        if "alexa" in user and "joke" in user:
            tell_joke(jokes)
            again = input("\nWould you like to hear another one? (yes/no): ").lower().strip()
            if again not in ("yes", "y"):
                print("\n🔈 Alexa: Bye-bye! Keep smiling 😄")
                break
        elif user in ("quit", "exit", "bye"):
            print("\n🔈 Alexa: Bye-bye! Keep smiling 😄")
            break
        else:
            print("🤔 Alexa: I didn’t quite get that. Try saying 'Alexa tell me a joke'.")

if __name__ == "__main__":
    main()
