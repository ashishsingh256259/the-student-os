import java.util.*;
public class StudentGrades {
    static double average(List<Integer> grades) {
        if(grades.isEmpty()) throw new IllegalArgumentException("No grades");
        int sum=0; for(int grade:grades){if(grade<0||grade>100)throw new IllegalArgumentException("Invalid grade");sum+=grade;}
        return (double)sum/grades.size();
    }
    public static void main(String[] args){
        List<Integer> grades=Arrays.asList(70,80,90);
        if(average(grades)!=80)throw new AssertionError();
        try{average(Arrays.asList(-1));throw new AssertionError();}catch(IllegalArgumentException expected){}
        System.out.println("Average: "+average(grades));
        System.out.println("Self-tests passed. Extend with student IDs and persistent storage.");
    }
}
