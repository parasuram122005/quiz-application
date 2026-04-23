
import json, os, random, time, threading

QUESTIONS = [
    {"q": "What is the output of print(type([]))?", "options": ["<class list>","<class dict>","<class tuple>","<class array>"], "ans": 0, "topic": "Python"},
    {"q": "Which data structure uses LIFO?", "options": ["Queue","Stack","Array","Linked List"], "ans": 1, "topic": "Data Structures"},
    {"q": "What does CPU stand for?", "options": ["Core Processing Unit","Central Process Unit","Central Processing Unit","Computer Processing Unit"], "ans": 2, "topic": "CS Basics"},
    {"q": "Which layer does HTTP work on?", "options": ["Transport","Network","Application","Data Link"], "ans": 2, "topic": "Networking"},
    {"q": "What is Big O of binary search?", "options": ["O(n)","O(log n)","O(n^2)","O(1)"], "ans": 1, "topic": "Algorithms"},
    {"q": "Which keyword is used for a function in Python?", "options": ["func","function","def","define"], "ans": 2, "topic": "Python"},
    {"q": "What is a primary key in a database?", "options": ["First column","Unique identifier","Indexed column","Foreign key"], "ans": 1, "topic": "CS Basics"},
    {"q": "Which symbol is used for comments in Python?", "options": ["//","/*","#","--"], "ans": 2, "topic": "Python"},
]

def run_quiz():
    name = input("Enter your name: ")
    questions = random.sample(QUESTIONS, len(QUESTIONS))
    score = 0
    topic_scores = {}
    print(f"\nWelcome {name}! {len(questions)} questions. Type 1-4 to answer.\n")
    for i, q in enumerate(questions, 1):
        print(f"Q{i}. {q['q']}")
        for j, opt in enumerate(q["options"], 1):
            print(f"  {j}. {opt}")
        try:
            ans = int(input("Your answer (1-4): ")) - 1
        except ValueError:
            ans = -1
        correct = q["ans"]
        topic = q["topic"]
        if topic not in topic_scores:
            topic_scores[topic] = [0, 0]
        topic_scores[topic][1] += 1
        if ans == correct:
            print("Correct!\n")
            score += 1
            topic_scores[topic][0] += 1
        else:
            print(f"Wrong! Answer: {q['options'][correct]}\n")
    print("=" * 35)
    print(f"Final Score: {score}/{len(questions)} ({score/len(questions)*100:.1f}%)")
    print("\nTopic-wise Performance:")
    for topic, (got, total) in topic_scores.items():
        print(f"  {topic:<20}: {got}/{total}")
    print("=" * 35)

if __name__ == "__main__":
    run_quiz()
