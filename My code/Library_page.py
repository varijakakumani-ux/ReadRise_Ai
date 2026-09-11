import tkinter as tk
from tkinter import ttk


STORIES = [
    {
        "title": "The Hidden Forest Clue",
        "topic": "Nature",
        "level": 4,
        "skill": "Text Evidence",
        "minutes": 5,
        "description": "Follow Maya as she uses muddy trails and bent grass to solve a creek mystery.",
    },
    {
        "title": "The Signal From Mars",
        "topic": "Space",
        "level": 4,
        "skill": "Main Idea",
        "minutes": 6,
        "description": "Help Ava connect strange signal patterns to an old rover discovery.",
    },
    {
        "title": "Nia Fixes the App",
        "topic": "Technology",
        "level": 5,
        "skill": "Cause and Effect",
        "minutes": 6,
        "description": "See how student feedback helps Nia improve her reading helper app.",
    },
    {
        "title": "The Lost Reading Crown",
        "topic": "Fantasy",
        "level": 3,
        "skill": "Inference",
        "minutes": 4,
        "description": "Use riddles, glowing maps, and castle clues to solve a magical quest.",
    },
]


class StoryLibraryPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="#f5f7fb")

        self.topic_filter = tk.StringVar(value="All")
        self.level_filter = tk.StringVar(value="All")

        self._build_page()
        self.render_stories()

    def _build_page(self):
        container = tk.Frame(self, bg="#f5f7fb")
        container.pack(fill="both", expand=True, padx=36, pady=28)

        header = tk.Frame(container, bg="#f5f7fb")
        header.pack(fill="x")

        tk.Label(
            header,
            text="Story Library",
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
            text="Choose a passage by topic, reading level, and skill.",
            bg="#f5f7fb",
            fg="#4b5563",
            font=("Segoe UI", 14),
        ).pack(anchor="w", pady=(8, 24))

        filters = tk.Frame(container, bg="#eef2ff", padx=18, pady=16)
        filters.pack(fill="x")

        tk.Label(
            filters,
            text="Topic",
            bg="#eef2ff",
            fg="#312e81",
            font=("Segoe UI", 11, "bold"),
        ).pack(side="left")

        topic_menu = ttk.Combobox(
            filters,
            textvariable=self.topic_filter,
            values=["All", "Nature", "Space", "Technology", "Fantasy"],
            state="readonly",
            width=16,
        )
        topic_menu.pack(side="left", padx=(8, 24))
        topic_menu.bind("<<ComboboxSelected>>", lambda event: self.render_stories())

        tk.Label(
            filters,
            text="Level",
            bg="#eef2ff",
            fg="#312e81",
            font=("Segoe UI", 11, "bold"),
        ).pack(side="left")

        level_menu = ttk.Combobox(
            filters,
            textvariable=self.level_filter,
            values=["All", "3", "4", "5"],
            state="readonly",
            width=10,
        )
        level_menu.pack(side="left", padx=(8, 24))
        level_menu.bind("<<ComboboxSelected>>", lambda event: self.render_stories())

        tk.Button(
            filters,
            text="Clear Filters",
            bg="#e0e7ff",
            fg="#312e81",
            activebackground="#c7d2fe",
            relief="flat",
            padx=16,
            pady=8,
            font=("Segoe UI", 10, "bold"),
            command=self.clear_filters,
            cursor="hand2",
        ).pack(side="right")

        self.story_frame = tk.Frame(container, bg="#f5f7fb")
        self.story_frame.pack(fill="both", expand=True, pady=(22, 0))

        self.status_label = tk.Label(
            container,
            text="",
            bg="#f5f7fb",
            fg="#065f46",
            font=("Segoe UI", 12),
        )
        self.status_label.pack(anchor="w", pady=(12, 0))

    def render_stories(self):
        for widget in self.story_frame.winfo_children():
            widget.destroy()

        filtered = []

        for story in STORIES:
            topic_matches = (
                self.topic_filter.get() == "All"
                or story["topic"] == self.topic_filter.get()
            )
            level_matches = (
                self.level_filter.get() == "All"
                or str(story["level"]) == self.level_filter.get()
            )

            if topic_matches and level_matches:
                filtered.append(story)

        if not filtered:
            tk.Label(
                self.story_frame,
                text="No stories match those filters.",
                bg="#f5f7fb",
                fg="#4b5563",
                font=("Segoe UI", 16),
            ).pack(anchor="w", pady=30)
            return

        for index, story in enumerate(filtered):
            card = tk.Frame(self.story_frame, bg="white", padx=22, pady=18)
            card.pack(fill="x", pady=8)

            top = tk.Frame(card, bg="white")
            top.pack(fill="x")

            tk.Label(
                top,
                text=story["title"],
                bg="white",
                fg="#111827",
                font=("Segoe UI", 18, "bold"),
            ).pack(side="left", anchor="w")

            tk.Label(
                top,
                text=f"{story['minutes']} min",
                bg="#eef2ff",
                fg="#4338ca",
                padx=10,
                pady=4,
                font=("Segoe UI", 10, "bold"),
            ).pack(side="right")

            meta = (
                f"{story['topic']}  •  "
                f"Level {story['level']}  •  "
                f"{story['skill']}"
            )

            tk.Label(
                card,
                text=meta,
                bg="white",
                fg="#4f46e5",
                font=("Segoe UI", 11, "bold"),
            ).pack(anchor="w", pady=(8, 8))

            tk.Label(
                card,
                text=story["description"],
                bg="white",
                fg="#4b5563",
                wraplength=760,
                justify="left",
                font=("Segoe UI", 12),
            ).pack(anchor="w")

            tk.Button(
                card,
                text="Open Story",
                bg="#4f46e5",
                fg="white",
                activebackground="#4338ca",
                activeforeground="white",
                relief="flat",
                padx=18,
                pady=9,
                font=("Segoe UI", 10, "bold"),
                command=lambda selected=story: self.open_story(selected),
                cursor="hand2",
            ).pack(anchor="e", pady=(14, 0))

    def clear_filters(self):
        self.topic_filter.set("All")
        self.level_filter.set("All")
        self.status_label.config(text="")
        self.render_stories()

    def open_story(self, story):
        # Load the story into the coach page and navigate there.
        self.status_label.config(
            text=f"Opening '{story['title']}' for Level {story['level']} practice."
        )
        try:
            coach = self.controller.frames.get("AIReadingCoachPage")
            if coach and hasattr(coach, "load_passage"):
                coach.load_passage(story)
        except Exception:
            pass
        self.controller.show_frame("AIReadingCoachPage")


if __name__ == "__main__":
    root = tk.Tk()
    page = StoryLibraryPage(root, root)
    page.pack(fill="both", expand=True)
    root.mainloop()
