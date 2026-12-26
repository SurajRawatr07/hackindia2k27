
#include <iostream>
#include <vector>
#include <string>
#include <memory>
#include <algorithm>
#include <numeric>
#include <utility>
#include <iomanip>

using namespace std;

class Student {
private:
    string name;
    int marks;

public:
    Student(string studentName, int studentMarks)
        : name(move(studentName)), marks(studentMarks) {}

    string getName() const {
        return name;
    }

    int getMarks() const {
        return marks;
    }

    void display() const {
        cout << "Name: " << name
             << " | Marks: " << marks << '\n';
    }
};

class StudentManager {
private:
    vector<unique_ptr<Student>> students;

public:
    void addStudent(string name, int marks) {
        if (marks < 0 || marks > 100) {
            cout << "Invalid marks!\n";
            return;
        }

        students.push_back(
            make_unique<Student>(move(name), marks)
        );
    }

    void displayStudents() const {
        for (const auto& student : students) {
            student->display();
        }
    }

    void showStatistics() const {
        if (students.empty()) return;

        int total = accumulate(
            students.begin(), students.end(), 0,
            [](int sum, const unique_ptr<Student>& student) {
                return sum + student->getMarks();
            }
        );

        double average =
            static_cast<double>(total) / students.size();

        cout << fixed << setprecision(2);
        cout << "Average Marks: " << average << '\n';
    }

    void sortStudents() {
        sort(students.begin(), students.end(),
            [](const auto& a, const auto& b) {
                return a->getMarks() > b->getMarks();
            }
        );
    }
};

int main() {
    StudentManager manager;

    manager.addStudent("Aarav", 85);
    manager.addStudent("Riya", 92);
    manager.addStudent("Suraj", 95);
    manager.addStudent("Aditya", 78);

    cout << "STUDENT PERFORMANCE SYSTEM\n";
    cout << "---------------------------\n";

    manager.sortStudents();
    manager.displayStudents();
    manager.showStatistics();

    return 0;
}
