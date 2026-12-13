import requests
import matplotlib.pyplot as plt

API_URL = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    students = response.json()

    scores = [85, 90, 78, 92, 88, 76, 95, 81, 89, 84]

    student_names = [student["name"] for student in students]

    average_score = sum(scores) / len(scores)

    print("Student Scores:")

    for name, score in zip(student_names, scores):
        print(f"{name}: {score}")

    print(f"\nAverage Score: {average_score:.2f}")

    plt.figure(figsize=(10, 5))
    plt.bar(student_names, scores)

    plt.axhline(
        average_score,
        color="red",
        linestyle="--",
        label=f"Average: {average_score:.2f}"
    )

    plt.xlabel("Students")
    plt.ylabel("Test Scores")
    plt.title("Student Test Score Analysis")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()

    plt.savefig("student_scores.png")
    plt.show()

except requests.RequestException as error:
    print("API Error:", error)