
import java.util.ArrayList;
import java.util.List;

class Student {
    private int id;
    private String name;
    private double marks;

    public Student(int id, String name, double marks) {
        this.id = id;
        this.name = name;
        this.marks = marks;
    }

    public void display() {
        System.out.println("ID: " + id);
        System.out.println("Name: " + name);
        System.out.println("Marks: " + marks);
        System.out.println("----------------");
    }
}

public class StudentManagement {

    public static void main(String[] args) {
        List<Student> students = new ArrayList<>();

        students.add(new Student(101, "Aarav", 85.5));
        students.add(new Student(102, "Riya", 92.0));
        students.add(new Student(103, "Suraj", 95.0));

        System.out.println("STUDENT MANAGEMENT SYSTEM");

        for (Student student : students) {
            student.display();
        }

        System.out.println("Total Students: " + students.size());
    }
}
