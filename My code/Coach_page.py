import tkinter as tk
from tkinter import ttk
import random
from ui_helpers import BG, PANEL, ACCENT
from ai_service import TOPICS, coach_feedback, generate_passage as make_ai_passage
from progress_data import record_story


PASSAGES = {
    "Nature": {
        "title": "The Hidden Forest Clue",
        "text": (
            "Maya walked through the forest after a night of rain. "
            "She noticed fresh mud near the creek and bent grass pointing away "
            "from the water. At first, the creek only seemed louder than usual. "
            "Then Maya realized the clues showed that water had rushed over the bank. "
            "She learned that nature leaves evidence for careful observers."
        ),
        "coach": "Look for the clues that help Maya understand what happened.",
    },
    "Space": {
        "title": "The Signal From Mars",
        "text": (
            "Ava watched a tiny signal blink on the observatory screen. "
            "The pattern repeated every few seconds. She checked an old rover map "
            "and saw that the signal came from a weather station covered in dust. "
            "Ava learned that small details can lead to big discoveries."
        ),
        "coach": "Find the pattern and explain why it matters.",
    },
    "Technology": {
        "title": "Nia Fixes the App",
        "text": (
            "Nia tested her reading app with classmates. The app highlighted hard words, "
            "but students still felt confused. Their notes showed that examples helped "
            "more than reminders. Nia changed the app so it explained words in context."
        ),
        "coach": "Notice what problem Nia finds and how she solves it.",
    },
}


class AIReadingCoachPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg=BG)

        self.topic_var = tk.StringVar(value="Nature")
        self.level_var = tk.IntVar(value=4)
        self.current_passage = None
        self.story_saved = False

        self._build_page()
        self.generate_passage()

    def _build_page(self):
        container = tk.Frame(self, bg="#f5f7fb")
        container.pack(fill="both", expand=True, padx=36, pady=28)

        header = tk.Frame(container, bg="#f5f7fb")
        header.pack(fill="x")

        tk.Label(
            header,
            text="AI Reading Coach",
            bg="#f5f7fb",
            fg="#111827",
            font=("Segoe UI", 28, "bold"),
        ).pack(side="left")

        ttk.Button(
            header,
            text="Generate New Passage",
            command=self.generate_passage,
        ).pack(side="right")

        ttk.Button(
            header,
            text="Back",
            command=lambda: self.controller.show_frame("ReadRiseFrontPage"),
        ).pack(side="right", padx=(8, 0))

        main = tk.Frame(container, bg="#f5f7fb")
        main.pack(fill="both", expand=True, pady=(28, 0))

        sidebar = tk.Frame(main, bg="#eef2ff", padx=20, pady=20)
        sidebar.pack(side="left", fill="y")

        tk.Label(
            sidebar,
            text="Customize",
            bg="#eef2ff",
            fg="#312e81",
            font=("Segoe UI", 18, "bold"),
        ).pack(anchor="w")

        tk.Label(
            sidebar,
            text="Topic",
            bg="#eef2ff",
            fg="#374151",
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w", pady=(22, 6))

        topic_menu = ttk.Combobox(
            sidebar,
            textvariable=self.topic_var,
            values=list(TOPICS.keys()),
            state="readonly",
            width=20,
        )
        topic_menu.pack(anchor="w")

        tk.Label(
            sidebar,
            text="Reading Level",
            bg="#eef2ff",
            fg="#374151",
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w", pady=(22, 6))

        level_scale = tk.Scale(
            sidebar,
            from_=1,
            to=8,
            orient="horizontal",
            variable=self.level_var,
            bg="#eef2ff",
            fg="#111827",
            highlightthickness=0,
        )
        level_scale.pack(anchor="w")

        self.coach_tip = tk.Label(
            sidebar,
            text="",
            bg="#eef2ff",
            fg="#4338ca",
            wraplength=220,
            justify="left",
            font=("Segoe UI", 12),
        )
        self.coach_tip.pack(anchor="w", pady=(28, 0))

        content = tk.Frame(main, bg="white", padx=28, pady=26)
        content.pack(side="left", fill="both", expand=True, padx=(24, 0))

        self.title_label = tk.Label(
            content,
            text="",
            bg="white",
            fg="#111827",
            font=("Segoe UI", 26, "bold"),
            anchor="w",
            justify="left",
        )
        self.title_label.pack(fill="x")

        self.level_label = tk.Label(
            content,
            text="",
            bg="white",
            fg="#4f46e5",
            font=("Segoe UI", 12, "bold"),
            anchor="w",
        )
        self.level_label.pack(fill="x", pady=(8, 18))

        self.passage_text = tk.Text(
            content,
            height=11,
            wrap="word",
            bg="#ffffff",
            fg="#1f2937",
            relief="flat",
            font=("Segoe UI", 15),
        )
        self.passage_text.pack(fill="both", expand=True)

        answer_area = tk.Frame(content, bg="white")
        answer_area.pack(fill="x", pady=(22, 0))

        tk.Label(
            answer_area,
            text="What do you think the passage is mostly about?",
            bg="white",
            fg="#111827",
            font=("Segoe UI", 13, "bold"),
        ).pack(anchor="w")

        self.answer_entry = tk.Text(
            answer_area,
            height=3,
            wrap="word",
            font=("Segoe UI", 12),
        )
        self.answer_entry.pack(fill="x", pady=(8, 10))

        tk.Button(
            answer_area,
            text="Ask Coach",
            bg="#4f46e5",
            fg="white",
            activebackground="#4338ca",
            activeforeground="white",
            relief="flat",
            padx=18,
            pady=10,
            font=("Segoe UI", 11, "bold"),
            command=self.give_feedback,
            cursor="hand2",
        ).pack(anchor="e")

        self.feedback_label = tk.Label(
            content,
            text="",
            bg="white",
            fg="#065f46",
            wraplength=560,
            justify="left",
            font=("Segoe UI", 12),
        )
        self.feedback_label.pack(anchor="w", pady=(14, 0))

        tk.Button(
            content,
            text="Mark Story Complete",
            bg="#059669",
            fg="white",
            activebackground="#047857",
            activeforeground="white",
            relief="flat",
            padx=18,
            pady=10,
            font=("Segoe UI", 11, "bold"),
            command=self.mark_story_complete,
            cursor="hand2",
        ).pack(anchor="e", pady=(16, 0))

    def generate_passage(self):
        topic = self.topic_var.get()
        story = make_ai_passage(topic=topic, level=self.level_var.get(), skill="main idea")
        passage = {
            "title": story["title"],
            "text": story["passage"],
            "coach": story["coach_tip"],
            "vocabulary": story["vocabulary"],
        }
        self.current_passage = passage
        self.story_saved = False

        level = self.level_var.get()

        extra_sentence = random.choice(
            [
                "As you read, circle one clue that proves your answer.",
                "Try to explain your answer using the words because or evidence.",
                "After reading, ask yourself what changed from beginning to end.",
            ]
        )

        self.title_label.config(text=passage["title"])
        self.level_label.config(text=f"Level {level} Reading Practice")
        self.coach_tip.config(text=f"Coach Tip: {passage['coach']}")

        self.passage_text.config(state="normal")
        self.passage_text.delete("1.0", tk.END)
        self.passage_text.insert("1.0", passage["text"] + "\n\n" + extra_sentence)
        self.passage_text.config(state="disabled")

        self.answer_entry.delete("1.0", tk.END)
        self.feedback_label.config(text="")

    def give_feedback(self):
        answer = self.answer_entry.get("1.0", tk.END).strip()
        passage = self.current_passage["text"] if self.current_passage else ""

        feedback = coach_feedback(passage, answer)

        self.feedback_label.config(text=f"AI Coach: {feedback}")

    def mark_story_complete(self):
        if not self.current_passage or self.story_saved:
            return

        record_story(
            title=self.current_passage["title"],
            vocabulary=self.current_passage.get("vocabulary", []),
            level=self.level_var.get(),
            skill="main idea",
        )
        self.story_saved = True
        self.feedback_label.config(text="Progress saved: story completed.")

    def load_passage(self, story):
        # Accept a story dict from the library and load into the coach page.
        self.topic_var.set(story.get("topic", "Nature"))
        self.level_var.set(story.get("level", 4))
        generated = make_ai_passage(
            topic=story.get("topic", "Nature"),
            level=story.get("level", 4),
            skill=story.get("skill", "main idea"),
        )
        self.current_passage = {
            "title": story.get("title", "Practice Passage"),
            "text": generated["passage"],
            "coach": generated["coach_tip"],
            "vocabulary": generated["vocabulary"],
        }
        self.story_saved = False
        # Re-render fields similar to generate_passage
        self.title_label.config(text=self.current_passage["title"])
        self.level_label.config(text=f"Level {self.level_var.get()} Reading Practice")
        self.coach_tip.config(text=f"Coach Tip: {self.current_passage['coach']}")
        self.passage_text.config(state="normal")
        self.passage_text.delete("1.0", tk.END)
        self.passage_text.insert("1.0", self.current_passage["text"])
        self.passage_text.config(state="disabled")
        self.feedback_label.config(text="")


if __name__ == "__main__":
    root = tk.Tk()
    page = AIReadingCoachPage(root, root)
    page.pack(fill="both", expand=True)
    root.mainloop()
