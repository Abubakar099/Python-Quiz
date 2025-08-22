COLOR_RED = "\033[31m"
COLOR_GREEN = "\033[32m"
COLOR_RESET = "\033[0m"
COLOR_YELLOW = "\033[33m"


questions_data = [
    {"question": "What is the capital of Pakistan?", "answer": "islamabad"},
    {"question": "What is the capital of India?", "answer": "new delhi"},
    {"question": "Which planet is known as the Red Planet?", "answer": "mars"},
    {"question": "What is the largest ocean on Earth?", "answer": "pacific ocean"}
]


def ask_single_question(question_text, correct_answer_text, question_number):
    """
    Asks a single question, checks the answer, and provides feedback.
    Returns True if the answer is correct, False otherwise.
    """
    user_answer = input(f"\nQuestion {question_number}: {question_text} ").strip().lower()

    if user_answer == correct_answer_text:
        print(f"{COLOR_GREEN}Correct! ✅{COLOR_RESET}")
        return True
    else:
        print(f"{COLOR_RED}Wrong Answer! ❌ The correct answer was: {correct_answer_text}{COLOR_RESET}")
        return False


def run_quiz():
    """Runs the entire quiz program."""
    current_score = 0
    total_questions = len(questions_data)

    print(f"{COLOR_YELLOW}\n--- Welcome to the General Knowledge Quiz! ---{COLOR_RESET}")
    print("Answer the questions to test your knowledge.")
    print("-" * 40)

    
    for i, q_data in enumerate(questions_data):
        question_number = i + 1
        
        if ask_single_question(q_data["question"], q_data["answer"], question_number):
            current_score += 1
        print("-" * 40) 

    
    print(f"{COLOR_YELLOW}\n--- Quiz Completed! ---{COLOR_RESET}")
    print(f"You scored {current_score} out of {total_questions} questions.")
    if current_score == total_questions:
        print(f"{COLOR_GREEN}Excellent work! You got all questions correct! 🎉{COLOR_RESET}")
    elif current_score >= total_questions / 2:
        print(f"{COLOR_YELLOW}Good job! Keep practicing!{COLOR_RESET}")
    else:
        print(f"{COLOR_RED}Keep learning! You'll get better with practice!{COLOR_RESET}")


if __name__ == "__main__":
    run_quiz()