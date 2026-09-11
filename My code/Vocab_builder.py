import tkinter as tk
from tkinter import ttk
from progress_data import record_word


VOCABULARY_WORDS = [
    {
        "word": "evidence",
        "definition": "Details from the text that prove or support an answer.",
        "example": "The muddy footprints were evidence that someone had walked there.",
    },
    {
        "word": "infer",
        "definition": "To figure something out using clues and what you already know.",
        "example": "I can infer that it rained because the ground is wet.",
    },
    {
        "word": "main idea",
        "definition": "The most important point or message in a passage.",
        "example": "The main idea of the story is that teamwork helps people solve problems.",
    },
    {
        "word": "context",
        "definition": "The words and sentences around a word that help explain it.",
        "example": "I used context to understand the meaning of the new word.",
    },
]


class VocabularyBuilderPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="#f5f7fb")

        self.current_index = 0
        self.showing_definition = False

        self._build_page()
        self.show_word()

    def _build_page(self):
        container = tk.Frame(self, bg="#f5f7fb")
        container.pack(fill="both", expand=True, padx=36, pady=28)

        header = tk.Frame(container, bg="#f5f7fb")
        header.pack(fill="x")

        tk.Label(
            header,
            text="Vocabulary Builder",
            bg="#f5f7fb",
            fg="#111827",
            font=("Segoe UI", 30, "bold"),
        ).pack(side="left")

        ttk.Button(
            header,
            text="Back",
            command=lambda: self.controller.show_frame("ReadRiseFrontPage"),
        ).pack(side="right")

        tk.Label(
            container,
            text="Practice important reading words with flashcards.",
            bg="#f5f7fb",
            fg="#4b5563",
            font=("Segoe UI", 14),
        ).pack(anchor="w", pady=(8, 28))

        self.card = tk.Frame(container, bg="white", padx=36, pady=34)
        self.card.pack(fill="both", expand=True)

        self.progress_label = tk.Label(
            self.card,
            text="",
            bg="white",
            fg="#4f46e5",
            font=("Segoe UI", 13, "bold"),
        )
        self.progress_label.pack(anchor="w")

        self.word_label = tk.Label(
            self.card,
            text="",
            bg="white",
            fg="#111827",
            font=("Segoe UI", 42, "bold"),
        )
        self.word_label.pack(pady=(70, 18))

        self.definition_label = tk.Label(
            self.card,
            text="",
            bg="white",
            fg="#374151",
            wraplength=680,
            justify="center",
            font=("Segoe UI", 16),
        )
        self.definition_label.pack()

        controls = tk.Frame(container, bg="#f5f7fb")
        controls.pack(fill="x", pady=(22, 0))

        self.prev_button = tk.Button(
            controls,
            text="Previous",
            bg="#e5e7eb",
            fg="#111827",
            relief="flat",
            padx=22,
            pady=12,
            font=("Segoe UI", 11, "bold"),
            command=self.previous_word,
            cursor="hand2",
        )
        self.prev_button.pack(side="left")

        self.flip_button = tk.Button(
            controls,
            text="Show Definition",
            bg="#4f46e5",
            fg="white",
            activebackground="#4338ca",
            activeforeground="white",
            relief="flat",
            padx=24,
            pady=12,
            font=("Segoe UI", 11, "bold"),
            command=self.flip_card,
            cursor="hand2",
        )
        self.flip_button.pack(side="left", padx=12)

        self.know_button = tk.Button(
            controls,
            text="I Know This",
            bg="#059669",
            fg="white",
            activebackground="#047857",
            activeforeground="white",
            relief="flat",
            padx=24,
            pady=12,
            font=("Segoe UI", 11, "bold"),
            command=self.mark_known,
            cursor="hand2",
        )
        self.know_button.pack(side="right")

        self.next_button = tk.Button(
            controls,
            text="Next",
            bg="#e5e7eb",
            fg="#111827",
            relief="flat",
            padx=22,
            pady=12,
            font=("Segoe UI", 11, "bold"),
            command=self.next_word,
            cursor="hand2",
        )
        self.next_button.pack(side="right", padx=12)

        self.status_label = tk.Label(
            container,
            text="",
            bg="#f5f7fb",
            fg="#065f46",
            font=("Segoe UI", 12),
        )
        self.status_label.pack(anchor="w", pady=(14, 0))

    def show_word(self):
        word_data = VOCABULARY_WORDS[self.current_index]
        self.showing_definition = False

        self.progress_label.config(
            text=f"Word {self.current_index + 1} of {len(VOCABULARY_WORDS)}"
        )
        self.word_label.config(text=word_data["word"])
        self.definition_label.config(text="Think about what this word means.")
        self.flip_button.config(text="Show Definition")
        self.status_label.config(text="")

    def flip_card(self):
        word_data = VOCABULARY_WORDS[self.current_index]

        if self.showing_definition:
            self.definition_label.config(text="Think about what this word means.")
            self.flip_button.config(text="Show Definition")
            self.showing_definition = False
        else:
            text = (
                f"{word_data['definition']}\n\n"
                f"Example: {word_data['example']}"
            )
            self.definition_label.config(text=text)
            self.flip_button.config(text="Hide Definition")
            self.showing_definition = True

    def next_word(self):
        self.current_index = (self.current_index + 1) % len(VOCABULARY_WORDS)
        self.show_word()

    def previous_word(self):
        self.current_index = (self.current_index - 1) % len(VOCABULARY_WORDS)
        self.show_word()

    def mark_known(self):
        word = VOCABULARY_WORDS[self.current_index]["word"]
        record_word(word)
        self.status_label.config(text=f"Nice. '{word}' was added to words learned.")
        self.after(900, self.next_word)


if __name__ == "__main__":
    root = tk.Tk()
    page = VocabularyBuilderPage(root, root)
    page.pack(fill="both", expand=True)
    root.mainloop()
