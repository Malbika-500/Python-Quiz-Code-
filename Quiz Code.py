import threading
import time
import sys

# Countdown timer
def countdown_timer(timer_expired, time_limit):
    for remaining in range(time_limit, 0, -1):
        mins, secs = divmod(remaining, 60)
        print(f"⏳ Time left: {mins:02d}:{secs:02d}", end='\r')
        if timer_expired[0]:
            return
        time.sleep(1)
    print("\n🕛 Time's up!")
    timer_expired[0] = True


# Ask a question
def ask_question(question, options, correct_answer, stats, question_number, hint=None, time_limit=20):
    print(f"\nQuestion {question_number}: {question}")
    for i, option in enumerate(options, 1):
        print(f"{chr(96 + i)}) {option}")
    if hint:
        print("Hint:", hint)

    print("Type a-d to answer, or 'skip' to skip this question.")

    timer_expired = [False]
    timer_thread = threading.Thread(target=countdown_timer, args=(timer_expired, time_limit))
    timer_thread.start()

    while not timer_expired[0]:
        answer = input("Choose (a-d or skip): ").lower()
        if answer == 'skip':
            timer_expired[0] = True
            print("⏭️ Question skipped. Your score may lower.")
            return None
        if answer in ['a', 'b', 'c', 'd']:
            timer_expired[0] = True
            index = ord(answer) - 97
            is_correct = options[index] == correct_answer
            feedback = "✅ Correct!" if is_correct else f"❌ Incorrect. The correct answer is: {correct_answer}"
            percentage = stats['correct'] if is_correct else stats['wrong']
            print(feedback)
            print(f"{percentage}% of users got this question {'right' if is_correct else 'wrong'}.")
            return is_correct
        else:
            print("Invalid option. Try again.")

    return False


# Select difficulty
def select_difficulty():
    print("\nChoose difficulty: 1. Easy 2. Medium 3. Hard")
    while True:
        try:
            choice = int(input("Enter (1-3): "))
            if choice in [1, 2, 3]:
                return choice
            print("Invalid choice. Try again.")
        except ValueError:
            print("Enter a number.")


# Set timer
def set_timer():
    print("\nSet your preferred time per question (in seconds):")
    while True:
        try:
            time_limit = int(input("Enter time (10-60): "))
            if 10 <= time_limit <= 60:
                return time_limit
            print("Please choose between 10 and 60 seconds.")
        except ValueError:
            print("Enter a number.")


# Show final stats
def show_final_statistics(score, total_questions, skipped_questions):
    print(f"\n📊 Final Statistics:")
    print(f"Total Questions: {total_questions}")
    print(f"Correct Answers: {score}")
    print(f"Incorrect/Timed Out: {total_questions - score - skipped_questions}")
    print(f"Skipped: {skipped_questions}")
    final_score = (score / total_questions) * 100
    print(f"Your score percentage: {final_score:.2f}%")

    # Feedback
    if final_score == 100:
        print("Perfect score! Amazing job!")
    elif final_score >= 70:
        print("Great work! You did really well.")
    elif final_score >= 40:
        print("Not bad, keep practicing!")
    else:
        print("Don’t give up! Try again and improve!")


# Main logic
def main():
    print("🎯 Welcome to the quiz Malbika made! Let’s test your brain!")

    questions = {
        1: [  # Easy
            {"question": "Which continent is the Sahara Desert located on?", "options": ["Asia", "Africa", "Australia", "Europe"], "correct_answer": "Africa", "stats": {"correct": 85, "wrong": 15}},
            {"question": "What is the largest ocean in the world?", "options": ["Atlantic", "Indian", "Arctic", "Pacific"], "correct_answer": "Pacific", "stats": {"correct": 80, "wrong": 20}},
            {"question": "Which country is famous for the Great Wall?", "options": ["China", "India", "Japan", "Thailand"], "correct_answer": "China", "stats": {"correct": 95, "wrong": 5}},
            {"question": "What is the name of the longest river in the world?", "options": ["Amazon", "Yangtze", "Mississippi", "Nile"], "correct_answer": "Nile", "stats": {"correct": 90, "wrong": 10}},
            {"question": "Which continent has the most countries?", "options": ["Africa", "Europe", "Asia", "South America"], "correct_answer": "Africa", "stats": {"correct": 92, "wrong": 8}},
            {"question": "What is the capital of Japan?", "options": ["Osaka", "Tokyo", "Kyoto", "Seoul"], "correct_answer": "Tokyo", "stats": {"correct": 88, "wrong": 12}},
            {"question": "Which desert is the largest in the world?", "options": ["Gobi", "Sahara", "Arabian", "Kalahari"], "correct_answer": "Sahara", "stats": {"correct": 85, "wrong": 15}},
            {"question": "What is the smallest country in the world?", "options": ["Monaco", "Nauru", "Vatican City", "Liechtenstein"], "correct_answer": "Vatican City", "stats": {"correct": 90, "wrong": 10}},
            {"question": "Which two countries share the longest international border?", "options": ["Russia and China", "Brazil and Argentina", "Canada and the United States", "India and China"], "correct_answer": "Canada and the United States", "stats": {"correct": 88, "wrong": 12}},
        ],
        2: [  # Medium
            {"question": "Which mountain range separates Europe from Asia?", "options": ["Alps", "Ural Mountains", "Andes", "Himalayas"], "correct_answer": "Ural Mountains", "stats": {"correct": 80, "wrong": 20}},
            {"question": "What is the capital of South Africa?", "options": ["Johannesburg", "Durban", "Pretoria", "Nairobi"], "correct_answer": "Pretoria", "stats": {"correct": 85, "wrong": 15}},
            {"question": "Which country has the most time zones?", "options": ["United States", "France", "Russia", "China"], "correct_answer": "France", "stats": {"correct": 75, "wrong": 25}},
            {"question": "Which is the deepest ocean in the world?", "options": ["Atlantic", "Arctic", "Indian", "Pacific"], "correct_answer": "Pacific", "stats": {"correct": 78, "wrong": 22}},
            {"question": "What is the largest island in the world?", "options": ["Australia", "Borneo", "Greenland", "Madagascar"], "correct_answer": "Greenland", "stats": {"correct": 90, "wrong": 10}},
            {"question": "Which river flows through Paris?", "options": ["Danube", "Rhine", "Thames", "Seine"], "correct_answer": "Seine", "stats": {"correct": 80, "wrong": 20}},
            {"question": "What is the tallest mountain in Africa?", "options": ["Mount Kenya", "Mount Kilimanjaro", "Mount Elgon", "Atlas Mountains"], "correct_answer": "Mount Kilimanjaro", "stats": {"correct": 85, "wrong": 15}},
            {"question": "Which country is completely landlocked?", "options": ["India", "China", "Nepal", "New Zealand"], "correct_answer": "Nepal", "stats": {"correct": 88, "wrong": 12}},
            {"question": "What is the capital of Canada?", "options": ["Toronto", "Vancouver", "Montreal", "Ottawa"], "correct_answer": "Ottawa", "stats": {"correct": 82, "wrong": 18}},
            {"question": "Which sea is shrinking due to irrigation?", "options": ["Black Sea", "Red Sea", "Aral Sea", "Caspian Sea"], "correct_answer": "Aral Sea", "stats": {"correct": 85, "wrong": 15}},
        ],
        3: [  # Hard
            {"question": "Which river forms the border between South Africa and Namibia?", "options": ["Limpopo River", "Orange River", "Vaal River", "Zambezi River"], "correct_answer": "Orange River", "stats": {"correct": 75, "wrong": 25}, "hint": "It shares a name with a citrus fruit."},
            {"question": "Which river forms part of the boundary between Nepal and India?", "options": ["Mahakali River", "Gandaki River", "Bagmati River", "Koshi River"], "correct_answer": "Mahakali River", "stats": {"correct": 80, "wrong": 20}, "hint": "It starts with 'Maha'."},
            {"question": "What is the least densely populated country in the world?", "options": ["Australia", "Mongolia", "Canada", "Namibia"], "correct_answer": "Mongolia", "stats": {"correct": 70, "wrong": 30}, "hint": "Its capital is Ulaanbaatar."},
            {"question": "Which country has the most natural lakes?", "options": ["Russia", "Brazil", "Canada", "USA"], "correct_answer": "Canada", "stats": {"correct": 90, "wrong": 10}, "hint": "Famous for maple syrup."},
            {"question": "What is the world's highest capital city by elevation?", "options": ["Quito, Ecuador", "La Paz, Bolivia", "Thimphu, Bhutan", "Kathmandu, Nepal"], "correct_answer": "La Paz, Bolivia", "stats": {"correct": 85, "wrong": 15}, "hint": "It's in Bolivia."},
            {"question": "Which country does not border the Caspian Sea?", "options": ["Kazakhstan", "Uzbekistan", "Turkmenistan", "Iran"], "correct_answer": "Uzbekistan", "stats": {"correct": 75, "wrong": 25}, "hint": "Its name ends with -stan and starts with 'Uz'."},
            {"question": "What is the longest mountain range in the world?", "options": ["Himalayas", "Andes", "Rockies", "Alps"], "correct_answer": "Andes", "stats": {"correct": 80, "wrong": 20}, "hint": "It's in South America."},
            {"question": "What is the smallest country by land area in South America?", "options": ["Suriname", "French Guiana", "Guyana", "Uruguay"], "correct_answer": "French Guiana", "stats": {"correct": 85, "wrong": 15}, "hint": "It's an overseas French territory."},
            {"question": "Which African country has the most pyramids?", "options": ["Sudan", "Egypt", "Ethiopia", "Libya"], "correct_answer": "Sudan", "stats": {"correct": 90, "wrong": 10}, "hint": "It's south of Egypt."},
            {"question": "What is the name of the sea located between Saudi Arabia and Africa?", "options": ["Arabian Sea", "Red Sea", "Mediterranean Sea", "Persian Gulf"], "correct_answer": "Red Sea", "stats": {"correct": 75, "wrong": 25}, "hint": "Its name is a color."},
        ]
    }

    while True:  # Loop so quiz can restart
        difficulty = select_difficulty()
        time_limit = set_timer()

        total_questions = 0
        score = 0
        skipped = 0

        for question_data in questions[difficulty]:
            total_questions += 1
            is_correct = ask_question(
                question_data["question"],
                question_data["options"],
                question_data["correct_answer"],
                question_data["stats"],
                total_questions,
                hint=question_data.get("hint"),
                time_limit=time_limit
            )
            if is_correct is True:
                score += 1
            elif is_correct is None:
                skipped += 1

        show_final_statistics(score, total_questions, skipped)

        again = input("\nDo you want to play another round? (y/n): ").lower()
        if again != 'y':
            print("\n🎉 Thanks for playing! Goodbye!")
            sys.exit()  # Properly closes the program


if __name__ == "__main__":
    main()
