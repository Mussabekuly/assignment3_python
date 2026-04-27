import os
import csv
import json


class FileManager:
    """Класс для проверки файлов и подготовки папок."""

    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        """Проверяет существование исходного CSV файла."""
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        else:
            print(f"Error: {self.filename} not found. Please download the file from LMS.")
            return False

    def create_output_folder(self, folder='output'):
        """Создает папку для результатов, если она отсутствует."""
        print("Checking output folder...")
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Output folder created: {folder}/")
        else:
            print(f"Output folder already exists: {folder}/")


class DataLoader:
    """Класс для загрузки и предварительного просмотра данных."""

    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        """Читает CSV файл и сохраняет данные в список словарей."""
        print("Loading data...")
        try:
            with open(self.filename, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                self.students = list(reader)
            print(f"Data loaded successfully: {len(self.students)} students")
            return self.students
        except FileNotFoundError:
            print("Error: File not found during loading.")
            return []

    def preview(self, n=5):
        """Выводит первые n строк данных."""
        print(f"First {n} rows:")
        print("-" * 30)
        for row in self.students[:n]:
            print(f"{row['student_id']} | {row['age']} | {row['gender']} | {row['country']} | GPA: {row['GPA']}")
        print("-" * 30)


class DataAnalyser:
    """Класс для проведения анализа (Вариант D: Топ-10 студентов)."""

    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        """Сортирует студентов по финальному баллу и выбирает топ-10."""
        sorted_students = sorted(
            self.students,
            key=lambda x: float(x['final_exam_score']),
            reverse=True
        )

        top_10_list = sorted_students[:10]

        self.result = {
            "analysis": "Top 10 Students by Exam Score",
            "total_students": len(self.students),
            "top_10": []
        }

        for i, s in enumerate(top_10_list, 1):
            self.result["top_10"].append({
                "rank": i,
                "student_id": s['student_id'],
                "country": s['country'],
                "major": s['major'],
                "final_exam_score": float(s['final_exam_score']),
                "GPA": float(s['GPA'])
            })

        return self.result

    def print_results(self):
        """Выводит результаты анализа в консоль."""
        print("Top 10 Students by Exam Score")
        print("-" * 30)
        for student in self.result["top_10"]:
            print(f"{student['rank']}. {student['student_id']} | {student['country']} | "
                  f"{student['major']} | Score: {student['final_exam_score']} | GPA: {student['GPA']}")
        print("-" * 30)


class ResultSaver:
    """Класс для сохранения результатов в JSON."""

    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        """Записывает словарь результатов в файл."""
        try:
            with open(self.output_path, 'w', encoding='utf-8') as f:
                json.dump(self.result, f, indent=4)
            print(f"Result saved to {self.output_path}")
        except Exception as e:
            print(f"Error saving file: {e}")


def main():
    """Точка входа в программу: интеграция всех классов."""
    fm = FileManager('students.csv')
    if not fm.check_file():
        print('Stopping program.')
        return
    fm.create_output_folder()

    dl = DataLoader('students.csv')
    dl.load()
    dl.preview()

    analyser = DataAnalyser(dl.students)
    analyser.analyse()
    analyser.print_results()

    saver = ResultSaver(analyser.result, 'output/result.json')
    saver.save_json()


if __name__ == "__main__":
    main()