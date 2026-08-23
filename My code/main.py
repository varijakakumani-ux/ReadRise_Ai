import tkinter as tk
from tkinter import ttk


class ReadRiseFrontPage(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("ReadRise AI")
        self.geometry("900x600")
        self.minsize(760, 520)
        self.configure(bg="#f5f7fb")
        self._build_page()

    def _build_page(self):
        container = tk.Frame(self, bg="#f5f7fb")
        container.pack(fill="both", expand=True, padx=40, pady=32)

        nav = tk.Frame(container, bg="#f5f7fb")
        nav.pack(fill="x")

        logo = tk.Label(
            nav,
            text="ReadRise AI",
            bg="#f5f7fb",
            fg="#1f2a44",
            font=("Segoe UI", 22, "bold"),
        )
        logo.pack(side="left")

        start_button = ttk.Button(nav, text="Start Reading")
        start_button.pack(side="right")

        hero = tk.Frame(container, bg="#f5f7fb")
        hero.pack(fill="both", expand=True, pady=(60, 20))

        left = tk.Frame(hero, bg="#f5f7fb")
        left.pack(side="left", fill="both", expand=True)

        title = tk.Label(
            left,
            text="Build stronger\nreading skills with\nan AI coach.",
            bg="#f5f7fb",
            fg="#111827",
            justify="left",
            font=("Segoe UI", 42, "bold"),
        )
        title.pack(anchor="w")

        subtitle = tk.Label(
            left,
            text=(
                "Practice personalized passages, learn new vocabulary, "
                "answer questions, and track your growth."
            ),
            bg="#f5f7fb",
            fg="#4b5563",
            justify="left",
            wraplength=460,
            font=("Segoe UI", 15),
        )
        subtitle.pack(anchor="w", pady=(18, 28))

        actions = tk.Frame(left, bg="#f5f7fb")
        actions.pack(anchor="w")

        primary = tk.Button(
            actions,
            text="Try AI Coach",
            bg="#4f46e5",
            fg="white",
            activebackground="#4338ca",
            activeforeground="white",
            relief="flat",
            padx=24,
            pady=12,
            font=("Segoe UI", 12, "bold"),
            cursor="hand2",
        )
        primary.pack(side="left")

        secondary = tk.Button(
            actions,
            text="View Progress",
            bg="#e5e7eb",
            fg="#111827",
            activebackground="#d1d5db",
            relief="flat",
            padx=24,
            pady=12,
            font=("Segoe UI", 12, "bold"),
            cursor="hand2",
        )
        secondary.pack(side="left", padx=(12, 0))

        right = tk.Frame(hero, bg="#eef2ff", padx=26, pady=26)
        right.pack(side="right", fill="y", padx=(36, 0))

        card_title = tk.Label(
            right,
            text="Today's Reading",
            bg="#eef2ff",
            fg="#312e81",
            font=("Segoe UI", 20, "bold"),
        )
        card_title.pack(anchor="w")

        stats = [
            ("Stories Completed", "3"),
            ("Words Learned", "18"),
            ("Reading Level", "Level 4"),
        ]

        for label, value in stats:
            row = tk.Frame(right, bg="white", padx=18, pady=14)
            row.pack(fill="x", pady=10)

            tk.Label(
                row,
                text=label,
                bg="white",
                fg="#374151",
                font=("Segoe UI", 11),
            ).pack(anchor="w")

            tk.Label(
                row,
                text=value,
                bg="white",
                fg="#111827",
                font=("Segoe UI", 20, "bold"),
            ).pack(anchor="w")

        coach = tk.Label(
            right,
            text="AI Coach: Look for the main idea, then prove it with one clue.",
            bg="#eef2ff",
            fg="#4338ca",
            wraplength=260,
            justify="left",
            font=("Segoe UI", 12),
        )
        coach.pack(anchor="w", pady=(16, 0))


if __name__ == "__main__":
    app = ReadRiseFrontPage()
    app.mainloop()