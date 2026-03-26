import java.util.*;
public class test {
    int age;
    String name;
     void display()
     {
        System.out.printf("my name is %s\nand I am  %d years old",name ,age);

     }
    public static void main(String [] args){
        test t = new test();
        Scanner sc = new Scanner(System.in);
        System.out.println("enter name = ");
        t.name = sc.nextLine();
        System.out.println("enter age = ");
        t.age = sc.nextInt();
        t.display();

    }
}
