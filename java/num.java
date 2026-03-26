import java.util.InputMismatchException;
import java.util.Scanner;

public class num {
    public static void main(String [] args){
        Scanner sc = new Scanner(System.in);
        int n;
        try {
            System.out.println("enter a num");
            n = sc.nextInt();

    }
    catch(InputMismatchException e){
        System.out.println(10);
    }
    
}}

