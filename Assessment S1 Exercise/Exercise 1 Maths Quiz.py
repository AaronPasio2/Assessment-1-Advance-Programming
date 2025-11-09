import random

def intro_screen():
    print("\n👐 WELCOME TO MATH CHALLENGE 👐")
    print("Choose your challenge mode:")
    print("1️⃣  Easy (1-digit numbers)")
    print("2️⃣  Moderate (2-digit numbers)")
    print("3️⃣  Advanced (4-digit numbers)")

def generate_number(mode):
    if mode == 1:
        return random.randint(1, 9)
    elif mode == 2:
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)

def choose_operator():
    return random.choice(["+", "-"])

def ask_question(q_num, n1, n2, op):
    print(f"\n Question {q_num}/10")
    print(f"What is {n1} {op} {n2}?")
    while True:
        reply = input("🤔 Your answer: ")
        if reply.lstrip('-').isdigit():
            return int(reply)
        else:
            print("⚠️ Please type a valid number!")

def evaluate_answer(user, correct, total_score):
    if user == correct:
        print(" 👏 Nice shot! +10 points!")
        return total_score + 10
    else:
        print("❌ Not quite right. Try again!")
        retry = input("Try again: ")
        if retry.lstrip('-').isdigit() and int(retry) == correct:
            print("✅ Great! +5 points!")
            return total_score + 5
        print(f"❌ The correct answer was {correct}")
        return total_score

def show_summary(points):
    print("\n🎉 ROUND COMPLETE 🎉")
    print(f"🎯 Total Score: {points}/100")

    if points >= 90:
        print("😁 Grade: A+ | Excellent")
    elif points >= 80:
        print("🙂 Grade: A | Good")
    elif points >= 70:
        print("😐 Grade: B | Average")
    elif points >= 60:
        print("😕 Grade: C | Poor")
    elif points >= 50:
        print("😥 Grade: D | Worst")
    else:
        print("😞 Grade: F | Try Again, You Got This!")

def play_quiz():
    playing = True
    while playing:
        intro_screen()
        while True:
            try:
                mode = int(input("Enter your choice (1-3): "))
                if mode in [1, 2, 3]:
                    break
                print("Invalid choice, try again!")
            except ValueError:
                print("Please enter 1, 2, or 3 only.")

        score = 0
        print("\n⚔️  Let's start the challenge!  ⚔️\n")

        for q in range(1, 11):
            n1, n2 = generate_number(mode), generate_number(mode)
            op = choose_operator()
            if op == '-' and n1 < n2:
                n1, n2 = n2, n1
            correct_ans = n1 + n2 if op == '+' else n1 - n2
            user_ans = ask_question(q, n1, n2, op)
            score = evaluate_answer(user_ans, correct_ans, score)

        show_summary(score)

        again = input("\n🔄 Play another round? (y/n): ").lower()
        if again != "y":
            print("\n🤗 Thanks for playing ! See you next time!")
            playing = False
        else:
            print("\nStarting a new round...\n")

if __name__ == "__main__":
    play_quiz()
