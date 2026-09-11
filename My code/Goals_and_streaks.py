import tkinter as tk
from tkinter import ttk
from progress_data import load_progress, update_goal


class GoalsAndStreaksPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="#f5f7fb")

        self.daily_minutes_goal = tk.IntVar(value=10)
        self.weekly_story_goal = tk.IntVar(value=5)

        progress = load_progress()
        self.weekly_story_goal.set(progress["weekly_goal"])
        self.minutes_read_today = 7
        self.stories_this_week = progress["stories_completed"]
        self.current_streak = progress["streak"]
        self.best_streak = 9

        self._build_page()

    def _build_page(self):
        container = tk.Frame(self, bg="#f5f7fb")
        container.pack(fill="both", expand=True, padx=36, pady=28)

        header = tk.Frame(container, bg="#f5f7fb")
        header.pack(fill="x")

        tk.Label(
            header,
            text="Goals & Streaks",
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
            text="Set reading goals and keep your practice streak growing.",
            bg="#f5f7fb",
            fg="#4b5563",
            font=("Segoe UI", 14),
        ).pack(anchor="w", pady=(8, 26))

        top = tk.Frame(container, bg="#f5f7fb")
        top.pack(fill="x")

        self._metric_card(
            top,
            title="Current Streak",
            value=f"{self.current_streak} days",
            detail="Keep reading today to protect your streak.",
            color="#eef2ff",
            accent="#4f46e5",
        ).pack(side="left", fill="x", expand=True, padx=(0, 12))

        self._metric_card(
            top,
            title="Best Streak",
            value=f"{self.best_streak} days",
            detail="Your longest reading streak so far.",
            color="#ecfdf5",
            accent="#059669",
        ).pack(side="left", fill="x", expand=True, padx=12)

        self._metric_card(
            top,
            title="Weekly Stories",
            value=f"{self.stories_this_week}/{self.weekly_story_goal.get()}",
            detail="Stories completed this week.",
            color="#fff7ed",
            accent="#ea580c",
        ).pack(side="left", fill="x", expand=True, padx=(12, 0))

        lower = tk.Frame(container, bg="#f5f7fb")
        lower.pack(fill="both", expand=True, pady=(30, 0))

        goal_panel = tk.Frame(lower, bg="white", padx=24, pady=22)
        goal_panel.pack(side="left", fill="both", expand=True, padx=(0, 14))

        tk.Label(
            goal_panel,
            text="Goal Settings",
            bg="white",
            fg="#111827",
            font=("Segoe UI", 22, "bold"),
        ).pack(anchor="w")

        self._goal_slider(
            goal_panel,
            label="Daily reading minutes",
            variable=self.daily_minutes_goal,
            from_=5,
            to=45,
        )

        self._goal_slider(
            goal_panel,
            label="Weekly stories",
            variable=self.weekly_story_goal,
            from_=1,
            to=12,
        )

        tk.Button(
            goal_panel,
            text="Save Goals",
            bg="#4f46e5",
            fg="white",
            activebackground="#4338ca",
            activeforeground="white",
            relief="flat",
            padx=24,
            pady=12,
            font=("Segoe UI", 11, "bold"),
            command=self.save_goals,
            cursor="hand2",
        ).pack(anchor="w", pady=(24, 0))

        self.status_label = tk.Label(
            goal_panel,
            text="",
            bg="white",
            fg="#065f46",
            font=("Segoe UI", 12),
        )
        self.status_label.pack(anchor="w", pady=(14, 0))

        coach_panel = tk.Frame(lower, bg="#eef2ff", padx=24, pady=22)
        coach_panel.pack(side="right", fill="both", expand=True, padx=(14, 0))

        tk.Label(
            coach_panel,
            text="AI Coach Plan",
            bg="#eef2ff",
            fg="#312e81",
            font=("Segoe UI", 22, "bold"),
        ).pack(anchor="w")

        self.plan_label = tk.Label(
            coach_panel,
            text=self._coach_plan_text(),
            bg="#eef2ff",
            fg="#3730a3",
            wraplength=310,
            justify="left",
            font=("Segoe UI", 13),
        )
        self.plan_label.pack(anchor="w", pady=(16, 24))

        tk.Label(
            coach_panel,
            text="Today",
            bg="#eef2ff",
            fg="#312e81",
            font=("Segoe UI", 17, "bold"),
        ).pack(anchor="w", pady=(8, 10))

        self._progress_row(
            coach_panel,
            label="Minutes read",
            current=self.minutes_read_today,
            goal=self.daily_minutes_goal.get(),
        )

        self._progress_row(
            coach_panel,
            label="Stories this week",
            current=self.stories_this_week,
            goal=self.weekly_story_goal.get(),
        )

    def _metric_card(self, parent, title, value, detail, color, accent):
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

    def _goal_slider(self, parent, label, variable, from_, to):
        wrapper = tk.Frame(parent, bg="white")
        wrapper.pack(fill="x", pady=(24, 0))

        value_label = tk.Label(
            wrapper,
            text=f"{label}: {variable.get()}",
            bg="white",
            fg="#111827",
            font=("Segoe UI", 12, "bold"),
        )
        value_label.pack(anchor="w")

        def update_label(value):
            value_label.config(text=f"{label}: {int(float(value))}")

        tk.Scale(
            wrapper,
            from_=from_,
            to=to,
            orient="horizontal",
            variable=variable,
            bg="white",
            fg="#111827",
            highlightthickness=0,
            command=update_label,
        ).pack(fill="x")

    def _progress_row(self, parent, label, current, goal):
        tk.Label(
            parent,
            text=f"{label}: {current}/{goal}",
            bg="#eef2ff",
            fg="#111827",
            font=("Segoe UI", 12, "bold"),
        ).pack(anchor="w", pady=(12, 4))

        ttk.Progressbar(
            parent,
            value=min(current / goal, 1) * 100,
            maximum=100,
        ).pack(fill="x")

    def _coach_plan_text(self):
        minutes_left = max(self.daily_minutes_goal.get() - self.minutes_read_today, 0)
        stories_left = max(self.weekly_story_goal.get() - self.stories_this_week, 0)

        return (
            f"Read for {minutes_left} more minutes today. "
            f"Complete {stories_left} more stories this week. "
            "A short passage now will help keep your streak alive."
        )

    def save_goals(self):
        update_goal(self.weekly_story_goal.get())
        self.status_label.config(text="Goals saved.")
        self.plan_label.config(text=self._coach_plan_text())


if __name__ == "__main__":
    root = tk.Tk()
    root.title("Test - Goals & Streaks")
    page = GoalsAndStreaksPage(root, root)
    page.pack(fill="both", expand=True)
    root.mainloop()
