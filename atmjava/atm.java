import java.util.*;

class acc {
    Scanner sc = new Scanner(System.in);
    int accno = 1001;
    double balance = 1000000;
    int pin = 1122;
}

class login extends acc{
     boolean log()
    {   
        try{
        System.out.println("enter the account no = ");
        int accountno = sc.nextInt();
        if(accountno == accno){
            System.out.println("enter the pin ");
            int pn = sc.nextInt();
            if(pn == pin){
                System.out.println("login successfuly");
                return true;
            }else{
                System.out.println("the pin is incorrect");
                return false;
            }    
        }else{
            System.out.println("account not found");
            return false;
        }
        }catch(Exception e){
            System.out.println("the input is invalid ");
            return  false;
        }
    }
}
class operations extends acc {
    public void checkbal(){
            System.out.println("the balance is "+balance);    
        }
    

    public void withdraw()
    {
        try{
            if(balance == 0){
                System.out.println("you dont have money to withdraw");
            }
            else{
                System.out.println("enter the amount =");
                double am = sc.nextDouble();
                balance = balance - am;
                System.out.println(am+" amount has been debited\nthe available balance is "+balance);
            }
        }catch(Exception ie){
            System.out.println("enter the right amount ");
            
        }
    }
    public void deposite()
    {
        try{
            System.out.println("enter the amount =");
            double d = sc.nextDouble();
            balance = balance + d;
            System.out.println("the amount is creadited \nThe total balance is "+balance);

        }catch(Exception ie){
            System.out.println("Enter the valid amount");
        }
    }
}

public class atm {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        operations op = new operations();
        login l = new login();
        if(l.log()){
        while (true) {
            System.out.println("-----MENU----");
            System.out.println("1.check balance\n2.withdraw\n3.deposite\n4.exite");
            System.out.println("enter your choice");
            int ch = sc.nextInt();
            if (ch == 1) {
                op.checkbal();
            }  else if(ch == 2){
                op.withdraw();
            } else if(ch == 3){
                op.deposite();
            }else if (ch == 4) {
                System.out.println("logging out");
                break;
            }else{
                System.out.println("invalid input");
            }

        }
    }else {
        System.out.println("login unsuccessful");
    }
    }
}
