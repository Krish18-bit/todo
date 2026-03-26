import java.util.Scanner;

public class queue {
    int maxsize = 5;
    
    int a[] = new int[maxsize];
    public Scanner sc = new Scanner(System.in);
    int f = -1 ;
    int r =-1;
    void insert(){
        if(r == maxsize - 1){
            System.out.println("queue is full");
        }else if(f==-1){
            r = r+1;
            f =0;
            System.out.println("enter the element= ");
            a[r] = sc.nextInt();
        }else{
            r= r+1;
            System.out.println("enter the element= ");
            a[r] = sc.nextInt();
        }
    }
    void delete(){
        if(r==-1){
            System.out.println("queue is empty");
        }else{
            System.out.println(a[f]+" is deleted");
            for(int i= f;i < r;i++){
            a[i]=a[i+1];
            }
            r--;
        }
    }
    void peep(){
        System.out.println("front = "+a[f]+"\nrear = "+a[r]);
        
    }

    void display(){
        if(r == -1){
            System.out.println("queue is empty");
        }
        else{
            for(int i = f;i<= r;i++){
                System.out.println(a[i]);
            }
        }
    }

    public static void main(String [] args) {
        queue q = new queue();
        int ch = 0;
        while(ch != 5){
        System.out.println("----menu----\n1.insert\n2.delete\n3.peep\n4.display\n5.exit\nchoose your choice=");
        Scanner sc = new Scanner(System.in);
    
        ch = sc.nextInt();
        if(ch  == 1){
            q.insert();
        }else if(ch ==2){
            q.delete();
        }else if(ch == 3){
            q.peep();
        }else if(ch == 4){
            q.display();
        }
        else{
            break;
        }
    }
        
    }
    
}
