
from .db import subjects_collection


subjects = [
    # Semester 1
    {"name": "Programming Fundamentals", "semester": 1},
    {"name": "Calculus and Analytical Geometry", "semester": 1},
    {"name": "Applied Physics", "semester": 1},
    {"name": "Introduction to Computing", "semester": 1},
    {"name": "English Composition", "semester": 1},

    # Semester 2
    {"name": "Object-Oriented Programming", "semester": 2},
    {"name": "Discrete Structures", "semester": 2},
    {"name": "Digital Logic Design", "semester": 2},
    {"name": "Communication Skills", "semester": 2},
    {"name": "Linear Algebra", "semester": 2},

    # Semester 3
    {"name": "Data Structures and Algorithms", "semester": 3},
    {"name": "Computer Organization and Assembly Language", "semester": 3},
    {"name": "Database Systems", "semester": 3},
    {"name": "Probability and Statistics", "semester": 3},
    {"name": "Software Engineering", "semester": 3},

    # Semester 4
    {"name": "Operating Systems", "semester": 4},
    {"name": "Design and Analysis of Algorithms", "semester": 4},
    {"name": "Computer Networks", "semester": 4},
    {"name": "Theory of Automata", "semester": 4},
    {"name": "Web Engineering", "semester": 4},

    # Semester 5
    {"name": "Artificial Intelligence", "semester": 5},
    {"name": "Information Security", "semester": 5},
    {"name": "Software Design and Architecture", "semester": 5},
    {"name": "Compiler Construction", "semester": 5},
    {"name": "Human Computer Interaction", "semester": 5},

    # Semester 6
    {"name": "Machine Learning", "semester": 6},
    {"name": "Mobile Application Development", "semester": 6},
    {"name": "Information Systems", "semester": 6},
    {"name": "Data Science", "semester": 6},
    {"name": "Cloud Computing", "semester": 6},

    # Semester 7
    {"name": "Cyber Security", "semester": 7},
    {"name": "Big Data Analytics", "semester": 7},
    {"name": "Professional Practices", "semester": 7},
    {"name": "Final Year Project I", "semester": 7},

    # Semester 8
    {"name": "Final Year Project II", "semester": 8},
    {"name": "Entrepreneurship", "semester": 8},
    {"name": "Elective Course", "semester": 8},
]


def seed_subjects():
    inserted = 0

    for subject in subjects:
        document_id = f"semester_{subject['semester']}_{subject['name']}"

        document_id = (
            document_id.lower()
            .replace(" ", "_")
            .replace("/", "_")
        )

        document_ref = subjects_collection.document(document_id)

        if not document_ref.get().exists:
            document_ref.set({
                **subject,
                "active": True
            })
            inserted += 1

    print("Firebase subject setup completed!")
    print("Total subjects:", len(subjects))
    print("New subjects added:", inserted)


if __name__ == "__main__":
    seed_subjects()
