import tkinter as tk
from tkinter import ttk

from progress_data import load_progress


class ProgressDashboardPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="#f5f7fb")
        self.content = None
        self._build_page()

    def _build_page(self):
        if self.content is not None:
            self.content.destroy()

        self.content = tk.Frame(self, bg="#f5f7fb")
        self.content.pack(fill="both", expand=True, padx=36, pady=28)

        progress = load_progress()
        stories_completed = progress["stories_completed"]
        words_learned = len(progress["words_learned"])
        reading_level = progress["reading_level"]
        weekly_goal = max(progress["weekly_goal"], 1)

        header = tk.Frame(self.content, bg="#f5f7fb")
        header.pack(fill="x")

        tk.Label(
            header,
            text="Progress Dashboard",
            bg="#f5f7fb",
            fg="#111827",
            font=("Segoe UI", 30, "bold"),
        ).pack(side="left")

        ttk.Button(
            header,
            text="Back to Home",
            command=lambda: self.controller.show_frame("ReadRiseFrontPage"),
        ).pack(side="right")

        tk.Label(
            self.content,
            text="Track your reading growth and see what to practice next.",
            bg="#f5f7fb",
            fg="#4b5563",
            font=("Segoe UI", 14),
        ).pack(anchor="w", pady=(8, 26))

        stats = tk.Frame(self.content, bg="#f5f7fb")
        stats.pack(fill="x")

        stories_left = max(weekly_goal - stories_completed, 0)
        self._stat_card(
            stats,
            "Stories Completed",
            str(stories_completed),
            f"{stories_left} more to reach your weekly goal",
            "#eef2ff",
            "#4f46e5",
        ).pack(side="left", fill="x", expand=True, padx=(0, 12))

        self._stat_card(
            stats,
            "Words Learned",
            str(words_learned),
            "Vocabulary grows when you finish stories and flashcards",
            "#ecfdf5",
            "#059669",
        ).pack(side="left", fill="x", expand=True, padx=12)

        self._stat_card(
            stats,
            "Reading Level",
            f"Level {reading_level}",
            f"Last practice skill: {progress['last_skill']}",
            "#fff7ed",
            "#ea580c",
        ).pack(side="left", fill="x", expand=True, padx=(12, 0))

        lower = tk.Frame(self.content, bg="#f5f7fb")
        lower.pack(fill="both", expand=True, pady=(30, 0))

        left_panel = tk.Frame(lower, bg="white", padx=24, pady=22)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 14))

        tk.Label(
            left_panel,
            text="Weekly Goal",
            bg="white",
            fg="#111827",
            font=("Segoe UI", 22, "bold"),
        ).pack(anchor="w")

        progress_value = min(stories_completed / weekly_goal, 1)

        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Reading.Horizontal.TProgressbar",
            troughcolor="#e5e7eb",
            background="#4f46e5",
            thickness=18,
        )

        ttk.Progressbar(
            left_panel,
            style="Reading.Horizontal.TProgressbar",
            value=progress_value * 100,
            maximum=100,
        ).pack(fill="x", pady=(18, 8))

        tk.Label(
            left_panel,
            text=f"{stories_completed} of {weekly_goal} stories completed",
            bg="white",
            fg="#4b5563",
            font=("Segoe UI", 12),
        ).pack(anchor="w")

        tk.Label(
            left_panel,
            text="Recent Activity",
            bg="white",
            fg="#111827",
            font=("Segoe UI", 18, "bold"),
        ).pack(anchor="w", pady=(32, 14))

        activities = progress["recent_activity"] or [
            "No activity yet. Complete a story or vocabulary card to begin."
        ]

        for activity in activities:
            row = tk.Frame(left_panel, bg="#f9fafb", padx=14, pady=10)
            row.pack(fill="x", pady=5)

            tk.Label(
                row,
                text=activity,
                bg="#f9fafb",
                fg="#374151",
                font=("Segoe UI", 12),
            ).pack(anchor="w")

        right_panel = tk.Frame(lower, bg="#eef2ff", padx=24, pady=22)
        right_panel.pack(side="right", fill="both", expand=True, padx=(14, 0))

        tk.Label(
            right_panel,
            text="AI Coach Suggestion",
            bg="#eef2ff",
            fg="#312e81",
            font=("Segoe UI", 22, "bold"),
        ).pack(anchor="w")

        tk.Label(
            right_panel,
            text=self._coach_suggestion(progress),
            bg="#eef2ff",
            fg="#3730a3",
            wraplength=310,
            justify="left",
            font=("Segoe UI", 13),
        ).pack(anchor="w", pady=(16, 24))

        tk.Label(
            right_panel,
            text="Words Learned",
            bg="#eef2ff",
            fg="#312e81",
            font=("Segoe UI", 17, "bold"),
        ).pack(anchor="w", pady=(8, 12))

        words = progress["words_learned"][-6:] or ["Start with evidence"]
        for word in words:
            tk.Label(
                right_panel,
                text=word,
                bg="#eef2ff",
                fg="#111827",
                font=("Segoe UI", 12, "bold"),
            ).pack(anchor="w", pady=3)

    def refresh_page(self):
        self._build_page()

    def _stat_card(self, parent, title, value, detail, color, accent):
        card = tk.Frame(parent, bg=color, padx=20, pady=18)

        tk.Label(
            card,
            text=title,
            bg=color,
            fg="#374151",
            font=("Segoe UI", 12, "bold"),
        ).pack(anchor="w")

        tk.Label(
            card,
            text=value,
            bg=color,
            fg=accent,
            font=("Segoe UI", 28, "bold"),
        ).pack(anchor="w", pady=(8, 4))

        tk.Label(
            card,
            text=detail,
            bg=color,
            fg="#4b5563",
            wraplength=210,
            justify="left",
            font=("Segoe UI", 10),
        ).pack(anchor="w")

        return card

    def _coach_suggestion(self, progress):
        if progress["stories_completed"] == 0:
            return "Start with one coach passage. After you complete it, this dashboard will update automatically."

        if progress["stories_completed"] < progress["weekly_goal"]:
            remaining = progress["weekly_goal"] - progress["stories_completed"]
            return f"You are making progress. Complete {remaining} more story this week and keep practicing {progress['last_skill']}."

        return "Weekly goal reached. Try a harder passage or review your newest vocabulary words."


if __name__ == "__main__":
    root = tk.Tk()
    page = ProgressDashboardPage(root, root)
    page.pack(fill="both", expand=True)
    root.mainloop()
