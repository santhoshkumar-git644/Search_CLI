/*
 * Sample Java code demonstrating HashMap and ArrayList usage
 * with object-oriented programming concepts
 */

import java.util.*;

public class StudentDatabase {
    private HashMap<Integer, Student> students;
    private ArrayList<String> courses;
    
    public StudentDatabase() {
        this.students = new HashMap<>();
        this.courses = new ArrayList<>();
    }
    
    // Add student to database
    public void addStudent(int id, String name, int age) {
        Student student = new Student(id, name, age);
        students.put(id, student);
    }
    
    // Search for student by ID
    public Student searchStudent(int id) {
        return students.get(id);
    }
    
    // Add course to list
    public void addCourse(String courseName) {
        courses.add(courseName);
    }
    
    // Inner class for Student
    class Student {
        private int id;
        private String name;
        private int age;
        
        public Student(int id, String name, int age) {
            this.id = id;
            this.name = name;
            this.age = age;
        }
        
        public String toString() {
            return "Student[id=" + id + ", name=" + name + ", age=" + age + "]";
        }
    }
}
