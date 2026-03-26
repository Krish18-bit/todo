import java.util.Scanner;

public class sample {
    
    public static void main(String srgs[])
    {
        int i,j;
        int k[] = new int[5];
        Scanner sc = new Scanner(System.in);  
        System.out.println("entr the elements ");
              for(i =0 ; i <5;i++){
                k[i]= sc.nextInt();

        }
       
        for(i=0;i<5;i++){
            System.out.println(k[i]);
        }
      
    }  
}
