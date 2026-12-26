
import java.util.ArrayList;
import java.util.List;

class Project {
    private String name;
    private String technology;
    private int score;

    public Project(String name, String technology, int score) {
        this.name = name;
        this.technology = technology;
        this.score = score;
    }

    public void displayProject() {
        System.out.println("Project: " + name);
        System.out.println("Technology: " + technology);
        System.out.println("Score: " + score);
        System.out.println("----------------------");
    }

    public int getScore() {
        return score;
    }
}

public class HackathonManager {

    public static void main(String[] args) {

        List<Project> projects = new ArrayList<>();

        projects.add(new Project("AI Assistant", "Python", 92));
        projects.add(new Project("Smart Dashboard", "Java", 88));
        projects.add(new Project("Data Analyzer", "Java", 95));

        System.out.println("HACKATHON PROJECT MANAGEMENT");
        System.out.println("============================");

        for (Project project : projects) {
            project.displayProject();
        }

        double average = projects.stream()
                .mapToInt(Project::getScore)
                .average()
                .orElse(0);

        System.out.println("Total Projects: " + projects.size());
        System.out.println("Average Score: " + average);
    }
}
