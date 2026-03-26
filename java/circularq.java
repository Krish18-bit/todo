import java.util.*;
public class circularq {
    int size =6;
    int arr[] = new int[size];
    Scanner sc = new Scanner(System.in);
    int  f=-1;
     int r=-1;
    int cs =-1;
    
    void insert(){
        if(cs == size-1){
            System.out.println("full");
        }else if(f==-1){
            f=0;
            System.out.println("enter a no=");
            int n = sc.nextInt();
            r= (r+1)%size;
            arr[r]=n;
            cs++;
        }
        else {
            System.out.println("enter a no=");
            int n = sc.nextInt();
            r= (r+1) % size;
            arr[r]=n;
            cs++;
        }
    }

    void delete(){
        int m ;
        if (cs == -1){
            System.out.println("empty");
        }else if(f==r){
             m = arr[f];
            f=r=-1;
            cs =cs -1;
            System.out.printf("%d has been deleted",m);
        }
        else{
            m = arr[f];
            f= (f+1)%size;
            cs --;
            System.out.printf("%d has been deleted",m);
        }
        

    }

    void display(){
        if(f==-1){
            System.out.println("empty");
        }else{
            int i = f;
            while (true){
                    System.out.println(arr[i]);
                    if(i == r){
                        break;
                    }
                    i = (i+1)%size;
            }
        }
    }
    void peek(){
        System.out.printf("front = %d\nrear=%d",f,r);

    }
     public static void main(String [] args) {
        circularq w = new circularq();
        int ch = 0;
        while(ch != 5){
        System.out.println("\n----menu----\n1.insert\n2.delete\n3.peep\n4.display\n5.exit\nchoose your choice=");
        Scanner sc = new Scanner(System.in);
    
        ch = sc.nextInt();
        if(ch  == 1){
            w.insert();
        }else if(ch ==2){
            w.delete();
        }else if(ch == 3){
            w.peek();
        }else if(ch == 4){
            w.display();
        }
        else{
            break;
        }
    }
        
    }
    }
    

