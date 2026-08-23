import tkinter as tk
from tkinter import ttk


class ProgressDashboardPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="#f5f7fb")

        self.stories_completed = 3
        self.words_learned = 18
        self.reading_level = 4
        self.weekly_goal = 5

        self._build_page()

    def _build_page(self):
        container = tk.Frame(self, bg="#f5f7fb")
        container.pack(fill="both", expand=True, padx=36, pady=28)

        header = tk.Frame(container, bg="#f5f7fb")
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
            command=lambda: controller.show_frame("ReadRiseFrontPage"),
        ).pack(side="right")

        subtitle = tk.Label(
            container,
            text="Track your reading growth and see what to practice next.",
            bg="#f5f7fb",
            fg="#4b5563",
            font=("Segoe UI", 14),
        )
        subtitle.pack(anchor="w", pady=(8, 26))

        stats = tk.Frame(container, bg="#f5f7fb")
        stats.pack(fill="x")

        self._stat_card(
            stats,
            title="Stories Completed",
            value=str(self.stories_completed),
            detail=f"{self.weekly_goal - self.stories_completed} more to reach your weekly goal",
            color="#eef2ff",
            accent="#4f46e5",
        ).pack(side="left", fill="x", expand=True, padx=(0, 12))

        self._stat_card(
            stats,
            title="Words Learned",
            value=str(self.words_learned),
            detail="Vocabulary is growing steadily",
            color="#ecfdf5",
            accent="#059669",
        ).pack(side="left", fill="x", expand=True, padx=12)

        self._stat_card(
            stats,
            title="Reading Level",
            value=f"Level {self.reading_level}",
            detail="Practicing main idea and evidence",
            color="#fff7ed",
            accent="#ea580c",
        ).pack(side="left", fill="x", expand=True, padx=(12, 0))

        lower = tk.Frame(container, bg="#f5f7fb")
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

        progress_value = self.stories_completed / self.weekly_goal

        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Reading.Horizontal.TProgressbar",
            troughcolor="#e5e7eb",
            background="#4f46e5",
            thickness=18,
        )

        progress = ttk.Progressbar(
            left_panel,
            style="Reading.Horizontal.TProgressbar",
            value=progress_value * 100,
            maximum=100,
        )
        progress.pack(fill="x", pady=(18, 8))

        tk.Label(
            left_panel,
            text=f"{self.stories_completed} of {self.weekly_goal} stories completed",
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

        activities = [
            "Completed The Signal From Mars",
            "Learned 5 new vocabulary words",
            "Practiced text evidence",
            "Moved up to Level 4",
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

        suggestion = (
            "You are doing well with main idea questions. "
            "Next, practice using exact evidence from the passage. "
            "Try answering with: 'I know this because the text says...'"
        )

        tk.Label(
            right_panel,
            text=suggestion,
            bg="#eef2ff",
            fg="#3730a3",
            wraplength=310,
            justify="left",
            font=("Segoe UI", 13),
        ).pack(anchor="w", pady=(16, 24))

        tk.Label(
            right_panel,
            text="Skills Practiced",
            bg="#eef2ff",
            fg="#312e81",
            font=("Segoe UI", 17, "bold"),
        ).pack(anchor="w", pady=(8, 12))

        skills = [
            ("Main Idea", 85),
            ("Vocabulary", 70),
            ("Text Evidence", 55),
        ]

        for skill, score in skills:
            tk.Label(
                right_panel,
                text=f"{skill}: {score}%",
                bg="#eef2ff",
                fg="#111827",
                font=("Segoe UI", 12, "bold"),
            ).pack(anchor="w", pady=(8, 3))

            ttk.Progressbar(
                right_panel,
                value=score,
                maximum=100,
            ).pack(fill="x")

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
            wraplength=200,
            justify="left",
            font=("Segoe UI", 10),
        ).pack(anchor="w")

        return card


if __name__ == "__main__":
    root = tk.Tk()
    page = ProgressDashboardPage(root, root)
    page.pack(fill="both", expand=True)
    root.mainloop()