import tkinter as tk
from tkinter import ttk
from ui_helpers import BG, CARD_BG, ACCENT, PANEL, configure_root
from progress_data import load_progress


class ReadRiseFrontPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="#f5f7fb")
        self._build_page()

    def _build_page(self):
        container = tk.Frame(self, bg=BG)
        container.pack(fill="both", expand=True, padx=40, pady=32)

        nav = tk.Frame(container, bg=BG)
        nav.pack(fill="x")

        logo = tk.Label(
            nav,
            text="ReadRise AI",
            bg=BG,
            fg="#1f2a44",
            font=("Segoe UI", 22, "bold"),
        )
        logo.pack(side="left")

        start_button = ttk.Button(nav, text="Start Reading", command=lambda: self.controller.show_frame("ReadingAssessmentPage"))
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
            command=lambda: self.controller.show_frame("AIReadingCoachPage"),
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
            command=lambda: self.controller.show_frame("ProgressDashboardPage"),
        )
        secondary.pack(side="left", padx=(12, 0))

        right = tk.Frame(hero, bg=PANEL, padx=26, pady=26)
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
            ("Stories Completed", "0"),
            ("Words Learned", "0"),
            ("Reading Level", "Level 4"),
        ]

        self.stat_value_labels = {}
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

            value_label = tk.Label(
                row,
                text=value,
                bg="white",
                fg="#111827",
                font=("Segoe UI", 20, "bold"),
            )
            value_label.pack(anchor="w")
            self.stat_value_labels[label] = value_label

        coach = tk.Label(
            right,
            text="AI Coach: Look for the main idea, then prove it with one clue.",
            bg=PANEL,
            fg=ACCENT,
            wraplength=260,
            justify="left",
            font=("Segoe UI", 12),
        )
        coach.pack(anchor="w", pady=(16, 0))
        self.refresh_page()

    def refresh_page(self):
        progress = load_progress()
        self.stat_value_labels["Stories Completed"].config(
            text=str(progress["stories_completed"])
        )
        self.stat_value_labels["Words Learned"].config(
            text=str(len(progress["words_learned"]))
        )
        self.stat_value_labels["Reading Level"].config(
            text=f"Level {progress['reading_level']}"
        )


if __name__ == "__main__":
    # Use an application controller that manages multiple pages/frames.
    from Goals_and_streaks import GoalsAndStreaksPage
    from Assessment_page import ReadingAssessmentPage
    from Coach_page import AIReadingCoachPage
    from Library_page import StoryLibraryPage
    from Dash_board import ProgressDashboardPage
    from Vocab_builder import VocabularyBuilderPage

    class App(tk.Tk):
        def __init__(self):
            super().__init__()
            configure_root(self)

            # Top navigation bar shared across pages
            nav = tk.Frame(self, bg=BG, padx=12, pady=8)
            nav.pack(fill="x")

            def nav_btn(text, target):
                return ttk.Button(nav, text=text, command=lambda: self.show_frame(target))

            nav_btn("Home", "ReadRiseFrontPage").pack(side="left", padx=6)
            nav_btn("Library", "StoryLibraryPage").pack(side="left", padx=6)
            nav_btn("Coach", "AIReadingCoachPage").pack(side="left", padx=6)
            nav_btn("Vocab", "VocabularyBuilderPage").pack(side="left", padx=6)
            nav_btn("Progress", "ProgressDashboardPage").pack(side="left", padx=6)
            nav_btn("Goals", "GoalsAndStreaksPage").pack(side="left", padx=6)
            nav_btn("Assessment", "ReadingAssessmentPage").pack(side="left", padx=6)

            container = tk.Frame(self)
            container.pack(fill="both", expand=True)
            container.grid_rowconfigure(0, weight=1)
            container.grid_columnconfigure(0, weight=1)

            self.frames = {}
            for F in (
                ReadRiseFrontPage,
                GoalsAndStreaksPage,
                ReadingAssessmentPage,
                AIReadingCoachPage,
                StoryLibraryPage,
                ProgressDashboardPage,
                VocabularyBuilderPage,
            ):
                page = F(container, self)
                page.grid(row=0, column=0, sticky="nsew")
                self.frames[F.__name__] = page

        def show_frame(self, name: str):
            frame = self.frames.get(name)
            if frame:
                if hasattr(frame, "refresh_page"):
                    frame.refresh_page()
                frame.tkraise()

    app = App()
    app.mainloop()
