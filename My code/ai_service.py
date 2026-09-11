import random


TOPICS = {
    "Nature": {
        "hero": "Maya",
        "place": "a quiet forest after a rainy night",
        "problem": "the creek sounded louder than usual",
        "clues": [
            "fresh mud showed where water had rushed over the bank",
            "bent grass pointed away from the creek",
            "small branches were caught on nearby rocks",
        ],
        "lesson": "nature leaves evidence that careful readers can study like clues",
        "words": ["evidence", "observe", "habitat", "impact"],
    },
    "Space": {
        "hero": "Ava",
        "place": "the school observatory",
        "problem": "a tiny signal kept blinking from Mars",
        "clues": [
            "the signal repeated in a steady pattern",
            "an old rover map showed a weather station nearby",
            "dust clouds appeared at the same time each day",
        ],
        "lesson": "small details can lead to big discoveries",
        "words": ["signal", "orbit", "pattern", "discovery"],
    },
    "Technology": {
        "hero": "Nia",
        "place": "the invention lab",
        "problem": "her reading app gave confusing advice",
        "clues": [
            "students understood better when examples were included",
            "the app highlighted words but ignored the whole sentence",
            "feedback notes showed which parts were unclear",
        ],
        "lesson": "useful technology improves when people learn from evidence",
        "words": ["feedback", "context", "prototype", "improve"],
    },
    "Sports": {
        "hero": "Jordan",
        "place": "the school gym before the championship game",
        "problem": "the team kept rushing and missing easy passes",
        "clues": [
            "the passing chart showed fewer mistakes during slower plays",
            "teammates scored more when they made space for each other",
            "the coach noticed that calm players made better choices",
        ],
        "lesson": "teamwork improves when people slow down and notice important details",
        "words": ["strategy", "teamwork", "focus", "momentum"],
    },
    "Fantasy": {
        "hero": "Lina",
        "place": "a lantern-lit library under the castle",
        "problem": "no one knew which door led to the lost reading crown",
        "clues": [
            "one map corner glowed when Lina read the old rhyme",
            "a dragon statue pointed toward a silver door",
            "the same symbol appeared on the crown and the library wall",
        ],
        "lesson": "brave readers solve problems by combining clues instead of guessing",
        "words": ["quest", "riddle", "ancient", "courage"],
    },
    "History": {
        "hero": "Sam",
        "place": "a museum exhibit about an old railroad town",
        "problem": "one faded diary changed what people knew about the town",
        "clues": [
            "the diary named workers who were missing from the display",
            "a train schedule matched the dates written in the diary",
            "an old photograph showed the same people beside the station",
        ],
        "lesson": "history becomes clearer when readers compare sources and evidence",
        "words": ["source", "timeline", "community", "legacy"],
    },
}


def generate_passage(topic="Nature", level=4, skill="main idea"):
    data = TOPICS.get(topic, TOPICS["Nature"])
    clues = random.sample(data["clues"], 2)

    if level <= 3:
        sentence_style = "short clear clues"
    elif level <= 5:
        sentence_style = "connected clues"
    else:
        sentence_style = "deeper evidence and inference"

    title = f"{topic}: The {skill.title()} Mission"

    passage = (
        f"{data['hero']} visited {data['place']}. "
        f"{data['hero']} noticed that {data['problem']}.\n\n"
        f"First, {clues[0]}. Then, {clues[1]}. "
        f"These details helped {data['hero']} understand the bigger idea.\n\n"
        f"The lesson was that {data['lesson']}. "
        f"This is a level {level} passage with {sentence_style}."
    )

    return {
        "title": title,
        "passage": passage,
        "text": passage,
        "vocabulary": data["words"],
        "coach_tip": f"Look for evidence that supports the {skill}.",
        "questions": [
            {
                "question": "What is the main idea of the passage?",
                "options": [
                    data["lesson"],
                    "The character wants to stop learning.",
                    "The setting is the only important part.",
                    "The story is mostly about guessing.",
                ],
                "answer": 0,
            },
            {
                "question": "What should a strong reader look for?",
                "options": [
                    "Only the first word",
                    "Evidence and clues",
                    "The shortest sentence",
                    "Random answers",
                ],
                "answer": 1,
            },
            {
                "question": "Why are the clues important?",
                "options": [
                    "They support the bigger idea.",
                    "They make the story harder for no reason.",
                    "They are not connected to the passage.",
                    "They replace the title.",
                ],
                "answer": 0,
            },
        ],
    }


def coach_feedback(passage, student_answer):
    answer = student_answer.lower().strip()

    if not answer:
        return "Write one idea first. Try: 'The passage is mostly about...'"

    evidence_words = [
        "because",
        "clue",
        "evidence",
        "text says",
        "i know",
        "passage says",
    ]

    has_evidence = any(word in answer for word in evidence_words)

    passage_words = set(
        passage.lower()
        .replace(".", "")
        .replace(",", "")
        .replace(":", "")
        .split()
    )

    answer_words = set(
        answer
        .replace(".", "")
        .replace(",", "")
        .replace(":", "")
        .split()
    )

    matching_words = [
        word for word in answer_words
        if word in passage_words and len(word) > 4
    ]

    if has_evidence and matching_words:
        return (
            "Nice job. You used evidence language and connected your answer "
            "to the passage. Now explain why that clue matters."
        )

    if has_evidence:
        return (
            "Good evidence language. Now make it stronger by naming one exact "
            "clue from the passage."
        )

    if matching_words:
        return (
            f"You connected to the passage with words like "
            f"{', '.join(matching_words[:3])}. Now add 'because' and explain "
            "your proof."
        )

    if len(answer.split()) < 6:
        return (
            "Good start. Add more detail. Try explaining what happened and "
            "why it matters."
        )

    return (
        "That sounds thoughtful. Now add proof from the passage using: "
        "'I know this because...'"
    )


def generate_quiz(topic="Nature", level=4, skill="main idea"):
    story = generate_passage(topic=topic, level=level, skill=skill)
    return story["questions"]


def score_quiz(questions, selected_answers):
    score = 0

    for index, question in enumerate(questions):
        if selected_answers.get(index) == question["answer"]:
            score += 1

    total = len(questions)
    percent = int((score / total) * 100) if total else 0

    if percent >= 85:
        reading_level = "Ready for the next level"
        suggestion = "Try a harder passage and keep proving answers with evidence."
    elif percent >= 60:
        reading_level = "Practicing this level"
        suggestion = "Stay at this level and reread the strongest clue before answering."
    else:
        reading_level = "Build confidence"
        suggestion = "Try a shorter passage and answer one question at a time."

    return {
        "score": score,
        "total": total,
        "percent": percent,
        "reading_level": reading_level,
        "suggestion": suggestion,
    }