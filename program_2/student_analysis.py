
import requests
import matplotlib.pyplot as plt

API_URL = "https://dummyjson.com/users?limit=10"


def fetch_students():
    response = requests.get(API_URL, timeout=20)
    response.raise_for_status()

    data = response.json()

    return data.get("users", [])


def process_students(students):
    records = []

    for student in students:
        student_id = student.get("id")
        name = student.get("firstName", "Unknown") + " " + student.get("lastName", "")

        # Sample marks for demonstration
        marks = (student_id * 7 + 35) % 51 + 50

        records.append((student_id, name, marks))

    return records


def calculate_average(records):
    total = 0

    for student in records:
        total += student[2]

    if records:
        average = total / len(records)
    else:
        average = 0

    return average


def display_students(records, average):
    print("\n========== STUDENT MARKS ==========")

    for student in records:
        print("\nStudent ID:", student[0])
        print("Name:", student[1])
        print("Marks:", student[2])

    print("\nAverage Marks:", round(average, 2))


def create_chart(records):
    if not records:
        print("No student data available for chart.")
        return

    names = [student[1] for student in records]
    marks = [student[2] for student in records]

    plt.figure(figsize=(10, 5))

    plt.bar(names, marks, color="skyblue")

    plt.xlabel("Student Name")
    plt.ylabel("Marks")
    plt.title("Student Marks Analysis")

    plt.xticks(rotation=45, ha="right")

    plt.tight_layout()

    plt.show()


def main():
    try:
        print("Fetching student data from API...")

        students = fetch_students()

        print("Students received:", len(students))

        records = process_students(students)

        average = calculate_average(records)

        display_students(records, average)

        create_chart(records)

    except requests.RequestException as error:
        print("API error:", error)

    except (ValueError, TypeError, KeyError) as error:
        print("Data processing error:", error)


if __name__ == "__main__":
    main()
