import tkinter as tk
from tkinter import ttk, messagebox
from ai_service import generate_quiz
from progress_data import record_assessment


QUESTIONS = [
    {
        "question": "What is the main idea of the passage?",
        "options": [
            "Careful readers use clues to understand the bigger idea.",
            "The character wants to stop reading.",
            "The passage is only about learning new words.",
            "The setting is more important than the problem.",
        ],
        "answer": 0,
    },
    {
        "question": "What should a strong reader do?",
        "options": [
            "Guess quickly and move on.",
            "Ignore confusing details.",
            "Connect clues and explain why they matter.",
            "Read only the first sentence.",
        ],
        "answer": 2,
    },
    {
        "question": "Why is text evidence important?",
        "options": [
            "It makes answers stronger.",
            "It makes stories shorter.",
            "It replaces vocabulary practice.",
            "It helps readers skip the passage.",
        ],
        "answer": 0,
    },
]


class ReadingAssessmentPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="#f5f7fb")

        self.current_question = 0
        self.score = 0
        self.questions = generate_quiz(topic="Nature", level=4, skill="text evidence")
        self.selected_answer = tk.IntVar(value=-1)

        self._build_page()
        self.show_question()

    def _build_page(self):
        self.container = tk.Frame(self, bg="#f5f7fb")
        self.container.pack(fill="both", expand=True, padx=36, pady=28)

        header = tk.Frame(self.container, bg="#f5f7fb")
        header.pack(fill="x")

        tk.Label(
            header,
            text="Reading Assessment",
            bg="#f5f7fb",
            fg="#111827",
            font=("Segoe UI", 30, "bold"),
        ).pack(side="left")

        ttk.Button(
            header,
            text="Back",
            command=lambda: self.controller.show_frame("ReadRiseFrontPage"),
        ).pack(side="right")

        self.progress_label = tk.Label(
            self.container,
            text="",
            bg="#f5f7fb",
            fg="#4b5563",
            font=("Segoe UI", 13),
        )
        self.progress_label.pack(anchor="w", pady=(8, 18))

        self.progress_bar = ttk.Progressbar(
            self.container,
            maximum=len(self.questions),
            value=0,
        )
        self.progress_bar.pack(fill="x", pady=(0, 28))

        card = tk.Frame(self.container, bg="white", padx=30, pady=28)
        card.pack(fill="both", expand=True)

        self.question_label = tk.Label(
            card,
            text="",
            bg="white",
            fg="#111827",
            wraplength=760,
            justify="left",
            font=("Segoe UI", 22, "bold"),
        )
        self.question_label.pack(anchor="w", pady=(0, 24))

        self.options_frame = tk.Frame(card, bg="white")
        self.options_frame.pack(fill="x")

        self.feedback_label = tk.Label(
            card,
            text="",
            bg="white",
            fg="#065f46",
            wraplength=720,
            justify="left",
            font=("Segoe UI", 13),
        )
        self.feedback_label.pack(anchor="w", pady=(24, 0))

        footer = tk.Frame(self.container, bg="#f5f7fb")
        footer.pack(fill="x", pady=(22, 0))

        self.next_button = tk.Button(
            footer,
            text="Submit Answer",
            bg="#4f46e5",
            fg="white",
            activebackground="#4338ca",
            activeforeground="white",
            relief="flat",
            padx=24,
            pady=12,
            font=("Segoe UI", 12, "bold"),
            cursor="hand2",
            command=self.submit_answer,
        )
        self.next_button.pack(side="right")

    def show_question(self):
        question_data = self.questions[self.current_question]

        self.selected_answer.set(-1)
        self.feedback_label.config(text="")
        self.next_button.config(text="Submit Answer", command=self.submit_answer)

        self.progress_label.config(
            text=f"Question {self.current_question + 1} of {len(QUESTIONS)}"
        )
        self.progress_bar.config(value=self.current_question)

        self.question_label.config(text=question_data["question"])

        for widget in self.options_frame.winfo_children():
            widget.destroy()

        for index, option in enumerate(question_data["options"]):
            option_button = tk.Radiobutton(
                self.options_frame,
                text=option,
                variable=self.selected_answer,
                value=index,
                bg="white",
                fg="#1f2937",
                activebackground="white",
                selectcolor="#eef2ff",
                font=("Segoe UI", 14),
                anchor="w",
                justify="left",
                wraplength=700,
                padx=10,
                pady=8,
            )
            option_button.pack(fill="x", anchor="w", pady=4)

    def submit_answer(self):
        selected = self.selected_answer.get()

        if selected == -1:
            messagebox.showwarning(
                "Choose an answer",
                "Pick one answer before moving on.",
            )
            return

        question_data = QUESTIONS[self.current_question]
        correct_answer = question_data["answer"]

        if selected == correct_answer:
            self.score += 1
            self.feedback_label.config(
                text="AI Coach: Correct. You used strong reading thinking."
            )
        else:
            correct_text = question_data["options"][correct_answer]
            self.feedback_label.config(
                text=f"AI Coach: Not quite. The best answer is: {correct_text}"
            )

        self.next_button.config(text="Next", command=self.next_question)

    def next_question(self):
        self.current_question += 1

        if self.current_question >= len(self.questions):
            self.show_results()
        else:
            self.show_question()

    def show_results(self):
        for widget in self.container.winfo_children():
            widget.destroy()

        tk.Label(
            self.container,
            text="Assessment Complete",
            bg="#f5f7fb",
            fg="#111827",
            font=("Segoe UI", 32, "bold"),
        ).pack(anchor="w")

        result_card = tk.Frame(self.container, bg="white", padx=30, pady=30)
        result_card.pack(fill="both", expand=True, pady=(28, 0))

        percent = int((self.score / len(self.questions)) * 100)

        if percent >= 85:
            level = "Ready for Level 5"
            numeric_level = 5
            suggestion = "Try harder passages and keep proving your answers with evidence."
        elif percent >= 60:
            level = "Practicing Level 4"
            numeric_level = 4
            suggestion = "Stay at this level and reread the paragraph with the strongest clue."
        else:
            level = "Build Confidence at Level 3"
            numeric_level = 3
            suggestion = "Try shorter passages and answer one question at a time."

        record_assessment(
            score=self.score,
            total=len(self.questions),
            reading_level=numeric_level,
            skill="text evidence",
        )

        tk.Label(
            result_card,
            text=f"{self.score} of {len(self.questions)} correct",
            bg="white",
            fg="#4f46e5",
            font=("Segoe UI", 34, "bold"),
        ).pack(anchor="w")

        tk.Label(
            result_card,
            text=level,
            bg="white",
            fg="#111827",
            font=("Segoe UI", 24, "bold"),
        ).pack(anchor="w", pady=(18, 10))

        tk.Label(
            result_card,
            text=f"AI Coach: {suggestion}",
            bg="white",
            fg="#374151",
            wraplength=720,
            justify="left",
            font=("Segoe UI", 14),
        ).pack(anchor="w", pady=(0, 28))

        tk.Button(
            result_card,
            text="Back to Home",
            bg="#4f46e5",
            fg="white",
            activebackground="#4338ca",
            activeforeground="white",
            relief="flat",
            padx=24,
            pady=12,
            font=("Segoe UI", 12, "bold"),
            command=lambda: self.controller.show_frame("ReadRiseFrontPage"),
            cursor="hand2",
        ).pack(anchor="w")


if __name__ == "__main__":
    root = tk.Tk()
    page = ReadingAssessmentPage(root, root)
    page.pack(fill="both", expand=True)
    root.mainloop()
