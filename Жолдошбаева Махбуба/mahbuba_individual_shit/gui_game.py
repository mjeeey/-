import tkinter as tk
import random


class MathTrainer:

    def __init__(self, root):

        self.root = root

        self.root.title("Math Trainer PRO")

        self.root.geometry("800x600")

        self.root.configure(bg="#1e1e2f")

        self.root.resizable(False, False)

        # GAME SETTINGS
        self.total_questions = 10

        self.time_per_question = 20

        # GAME STATE
        self.score = 0

        self.question_count = 0

        self.correct_answer = 0

        self.time_left = self.time_per_question

        self.level = 1

        self.timer_job = None

        self.answered = False

        self.game_started = False

        # TITLE
        self.title_label = tk.Label(
            root,
            text="🎮 Math Trainer PRO",
            font=("Arial", 30, "bold"),
            fg="white",
            bg="#1e1e2f"
        )

        self.title_label.pack(pady=20)

        # INFO
        self.info_label = tk.Label(
            root,
            text="Выберите уровень сложности",
            font=("Arial", 16),
            fg="lightgray",
            bg="#1e1e2f"
        )

        self.info_label.pack()

        # LEVEL FRAME
        self.level_frame = tk.Frame(
            root,
            bg="#1e1e2f"
        )

        self.level_frame.pack(pady=25)

        # LEVEL BUTTONS
        self.easy_btn = tk.Button(
            self.level_frame,
            text="🟢 Лёгкий",
            font=("Arial", 15, "bold"),
            width=18,
            height=2,
            bg="#4CAF50",
            fg="white",
            bd=0,
            cursor="hand2",
            command=lambda: self.start_game(1)
        )

        self.easy_btn.pack(pady=10)

        self.medium_btn = tk.Button(
            self.level_frame,
            text="🟡 Средний",
            font=("Arial", 15, "bold"),
            width=18,
            height=2,
            bg="#FF9800",
            fg="white",
            bd=0,
            cursor="hand2",
            command=lambda: self.start_game(2)
        )

        self.medium_btn.pack(pady=10)

        self.hard_btn = tk.Button(
            self.level_frame,
            text="🔴 Сложный",
            font=("Arial", 15, "bold"),
            width=18,
            height=2,
            bg="#F44336",
            fg="white",
            bd=0,
            cursor="hand2",
            command=lambda: self.start_game(3)
        )

        self.hard_btn.pack(pady=10)

        # QUESTION COUNTER
        self.progress_label = tk.Label(
            root,
            text="",
            font=("Arial", 14),
            fg="lightgray",
            bg="#1e1e2f"
        )

        # TIMER
        self.timer_label = tk.Label(
            root,
            text="",
            font=("Arial", 18, "bold"),
            fg="#00E5FF",
            bg="#1e1e2f"
        )

        # QUESTION
        self.question_label = tk.Label(
            root,
            text="",
            font=("Arial", 34, "bold"),
            fg="white",
            bg="#1e1e2f"
        )

        # ANSWER INPUT
        self.answer_entry = tk.Entry(
            root,
            font=("Arial", 26),
            justify="center",
            width=10
        )

        self.answer_entry.bind(
            "<Return>",
            lambda event: self.check_answer()
        )

        # RESULT
        self.result_label = tk.Label(
            root,
            text="",
            font=("Arial", 18, "bold"),
            bg="#1e1e2f"
        )

        # ANSWER BUTTON
        self.answer_button = tk.Button(
            root,
            text="Ответить",
            font=("Arial", 16, "bold"),
            width=15,
            height=2,
            bg="#2196F3",
            fg="white",
            bd=0,
            cursor="hand2",
            command=self.check_answer
        )

        # RESTART BUTTON
        self.restart_button = tk.Button(
            root,
            text="🔁 Играть снова",
            font=("Arial", 16, "bold"),
            width=18,
            height=2,
            bg="#9C27B0",
            fg="white",
            bd=0,
            cursor="hand2",
            command=self.reset_game
        )

    # START GAME
    def start_game(self, level):

        self.level = level

        self.score = 0

        self.question_count = 0

        self.game_started = True

        self.level_frame.pack_forget()

        self.info_label.config(
            text="Решайте математические задачи 👇"
        )

        self.progress_label.pack(pady=5)

        self.timer_label.pack(pady=5)

        self.question_label.pack(pady=40)

        self.answer_entry.pack(pady=10)

        self.answer_button.pack(pady=20)

        self.result_label.pack(pady=10)

        self.next_question()

    # GENERATE QUESTION
    def generate_question(self):

        if self.level == 1:

            num1 = random.randint(1, 20)

            num2 = random.randint(1, 20)

            operation = random.choice(["+", "-"])

        elif self.level == 2:

            num1 = random.randint(10, 50)

            num2 = random.randint(5, 30)

            operation = random.choice(["+", "-", "*"])

        else:

            num1 = random.randint(20, 100)

            num2 = random.randint(10, 50)

            operation = random.choice(["+", "-", "*"])

        # Avoid negative answers
        if operation == "-" and num1 < num2:

            num1, num2 = num2, num1

        # CALCULATE ANSWER
        if operation == "+":

            answer = num1 + num2

        elif operation == "-":

            answer = num1 - num2

        else:

            answer = num1 * num2

        question = f"{num1} {operation} {num2} = ?"

        return question, answer

    # NEXT QUESTION
    def next_question(self):

        # STOP OLD TIMER
        if self.timer_job:

            self.root.after_cancel(self.timer_job)

            self.timer_job = None

        self.answered = False

        # END GAME
        if self.question_count >= self.total_questions:

            self.finish_game()

            return

        self.question_count += 1

        # UPDATE PROGRESS
        self.progress_label.config(
            text=f"Вопрос {self.question_count} из {self.total_questions}"
        )

        # GET NEW QUESTION
        question, answer = self.generate_question()

        self.correct_answer = answer

        self.question_label.config(text=question)

        # CLEAR INPUT
        self.answer_entry.delete(0, tk.END)

        self.answer_entry.focus()

        # RESET RESULT
        self.result_label.config(text="")

        # RESET TIMER
        self.time_left = self.time_per_question

        self.update_timer()

    # TIMER
    def update_timer(self):

        self.timer_label.config(
            text=f"⏱️ Осталось времени: {self.time_left} сек"
        )

        if self.time_left > 0:

            self.time_left -= 1

            self.timer_job = self.root.after(
                1000,
                self.update_timer
            )

        else:

            if not self.answered:

                self.answered = True

                self.result_label.config(
                    text=f"⏰ Время вышло! Ответ: {self.correct_answer}",
                    fg="#F44336"
                )

                self.timer_job = self.root.after(
                    1500,
                    self.next_question
                )

    # CHECK ANSWER
    def check_answer(self):

        if self.answered:

            return

        self.answered = True

        # STOP TIMER
        if self.timer_job:

            self.root.after_cancel(self.timer_job)

            self.timer_job = None

        user_answer = self.answer_entry.get().strip()

        # CHECK EMPTY INPUT
        if user_answer == "":

            self.result_label.config(
                text="⚠️ Введите ответ",
                fg="#FF9800"
            )

            self.answered = False

            self.update_timer()

            return

        # CHECK NUMBERS ONLY
        if not user_answer.lstrip("-").isdigit():

            self.result_label.config(
                text="⚠️ Введите только число",
                fg="#FF9800"
            )

            self.answered = False

            self.update_timer()

            return

        # CHECK CORRECTNESS
        if int(user_answer) == self.correct_answer:

            self.score += 1

            self.result_label.config(
                text="✅ Правильно!",
                fg="#4CAF50"
            )

        else:

            self.result_label.config(
                text=f"❌ Неправильно! Ответ: {self.correct_answer}",
                fg="#F44336"
            )

        # NEXT QUESTION
        self.root.after(
            1200,
            self.next_question
        )

    # FINISH GAME
    def finish_game(self):

        self.game_started = False

        self.question_label.config(
            text=f"🏁 Ваш результат: {self.score}/{self.total_questions}"
        )

        if self.score == self.total_questions:

            result_text = "💎 Идеально!"

            result_color = "#4CAF50"

        elif self.score >= 7:

            result_text = "🔥 Отличный результат!"

            result_color = "#2196F3"

        elif self.score >= 4:

            result_text = "👍 Хорошо!"

            result_color = "#FF9800"

        else:

            result_text = "📚 Нужно ещё потренироваться"

            result_color = "#F44336"

        self.result_label.config(
            text=result_text,
            fg=result_color
        )

        self.answer_entry.pack_forget()

        self.answer_button.pack_forget()

        self.restart_button.pack(pady=30)

    # RESET GAME
    def reset_game(self):

        # STOP TIMER
        if self.timer_job:

            self.root.after_cancel(self.timer_job)

            self.timer_job = None

        self.restart_button.pack_forget()

        self.level_frame.pack(pady=25)

        self.info_label.config(
            text="Выберите уровень сложности"
        )

        self.progress_label.config(text="")

        self.timer_label.config(text="")

        self.question_label.config(text="")

        self.result_label.config(text="")

        self.answer_entry.pack_forget()

        self.answer_button.pack_forget()

        self.answer_entry.pack(pady=10)

        self.answer_button.pack(pady=20)


# START APP
root = tk.Tk()

game = MathTrainer(root)

root.mainloop()