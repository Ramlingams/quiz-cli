import json
import random
import time
from utils import load_questions, clear_screen

def ask_question(q):   //comments to update    print("\n" + q["question"])
    options = q["options"]
    random.shuffle(options)
    for i, opt in enumerate(options, 1):
        print(f"{i}. {opt}")
    while True:
        ans = input("Your answer (1-4): ").strip()
        if ans in ("1","2","3","4"):
            idx = int(ans)-1
            return options[idx] == q["answer"]
        print("Please enter a number between 1 and 4.")

def run_quiz(questions, num_questions=5):
    score = 0
    asked = random.sample(questions, min(num_questions, len(questions)))
    for i, q in enumerate(asked, 1):
        print(f"\nQuestion {i} of {len(asked)}")
        correct = ask_question(q)
        if correct:
            print("Correct! ✅")
            score += 1
        else:
            print(f"Wrong ❌  — Correct answer: {q['answer']}")
        time.sleep(0.6)
    return score, len(asked)

def main():
    clear_screen()
    print("=== Quiz CLI ===")
    questions = load_questions("questions.json")
    if not questions:
        print("No questions found. Please add questions to questions.json")
        return
    try:
        num = int(input(f"How many questions would you like? (1-{len(questions)}): ").strip())
    except:
        num = 5
    num = max(1, min(num, len(questions)))
    start = input("Press Enter to start the quiz...")
    start_time = time.time()
    score, total = run_quiz(questions, num)
    elapsed = time.time() - start_time
    print("\n=== Results ===")
    print(f"Score: {score}/{total}")
    print(f"Percentage: {score/total*100:.1f}%")
    print(f"Time taken: {elapsed:.1f} seconds")
    print("Thanks for playing!")
    print("To add or edit questions, open questions.json")

if __name__ == "__main__":
    main()
