
#include <iostream>
#include <vector>
#include <string>
#include <memory>
#include <algorithm>
#include <numeric>
#include <iomanip>
#include <utility>

using namespace std;

class Project {
private:
    string name;
    string technology;
    int score;

public:
    Project(string n, string tech, int s)
        : name(move(n)), technology(move(tech)), score(s) {}

    void display() const {
        cout << "Project: " << name
             << "\nTechnology: " << technology
             << "\nScore: " << score << "/100\n";
        cout << "--------------------------\n";
    }

    int getScore() const {
        return score;
    }
};

class HackathonManager {
private:
    vector<unique_ptr<Project>> projects;

public:
    void addProject(string name, string technology, int score) {
        if (score < 0 || score > 100) {
            cout << "Invalid score!\n";
            return;
        }

        projects.push_back(make_unique<Project>(
            move(name), move(technology), score
        ));
    }

    void displayProjects() const {
        for (const auto& project : projects) {
            project->display();
        }
    }

    void showStatistics() const {
        if (projects.empty()) {
            cout << "No projects available.\n";
            return;
        }

        int total = accumulate(
            projects.begin(), projects.end(), 0,
            [](int sum, const unique_ptr<Project>& p) {
                return sum + p->getScore();
            }
        );

        double average =
            static_cast<double>(total) / projects.size();

        cout << fixed << setprecision(2);
        cout << "Total Projects: " << projects.size() << '\n';
        cout << "Average Score: " << average << '\n';
    }
};

int main() {
    HackathonManager manager;

    manager.addProject("AI Assistant", "Python", 92);
    manager.addProject("Smart Dashboard", "C++", 88);
    manager.addProject("Data Analyzer", "C++", 95);

    cout << "HACKATHON PROJECT MANAGER\n";
    cout << "=========================\n";

    manager.displayProjects();
    manager.showStatistics();

    return 0;
}
