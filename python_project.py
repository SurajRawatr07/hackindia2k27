
"""
Python Data Analysis Project
Demonstrates core Python programming concepts.
"""

import json
from datetime import datetime

class HackathonAnalytics:

    def __init__(self, project_name):
        self.project_name = project_name
        self.teams = []

    def add_team(self, name, score, language):
        team = {
            "name": name,
            "score": score,
            "language": language,
            "timestamp": datetime.now().isoformat()
        }
        self.teams.append(team)

    def calculate_average(self):
        if not self.teams:
            return 0
        return sum(team["score"] for team in self.teams) / len(self.teams)

    def get_top_team(self):
        if not self.teams:
            return None
        return max(self.teams, key=lambda team: team["score"])

    def filter_teams(self, minimum_score):
        return [
            team for team in self.teams
            if team["score"] >= minimum_score
        ]

    def save_data(self, filename):
        with open(filename, "w") as file:
            json.dump(self.teams, file, indent=4)

    def display_report(self):
        print(f"\nProject: {self.project_name}")
        print("Total Teams:", len(self.teams))
        print("Average Score:", self.calculate_average())
        print("Top Team:", self.get_top_team())

        for team in self.teams:
            print(team)


if __name__ == "__main__":
    analytics = HackathonAnalytics("Hack The Winter")

    analytics.add_team("Alpha", 95, "Python")
    analytics.add_team("Beta", 82, "JavaScript")
    analytics.add_team("Gamma", 90, "Java")
    analytics.add_team("Delta", 75, "Python")

    analytics.display_report()

    print("\nTeams scoring above 85:")
    print(analytics.filter_teams(85))

    analytics.save_data("hackathon_teams.json")
