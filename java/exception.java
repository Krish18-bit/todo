import java.util.Scanner;

public class exception {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int a[] = new int[3];
        int i;
        try{
            System.out.println("enter the num in array");
            for(i = 0;i<3;i++){
                a[i]= sc.nextInt();

            }
            System.out.println("enter the index of array");
            int n = sc.nextInt();
            System.out.printf("the index is %d and the value is %d",n,a[n]);

        }
        catch(ArrayIndexOutOfBoundsException e){
            System.out.println("invalid index ");
        }
    }
    
}
