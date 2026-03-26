
public class dividenum {
    public static void main(String [] args){
        
        try{
            int num1 = 5;
            int num2 = 5;
            int r = num1/num2;
            System.out.println(r);

        }
        catch(ArithmeticException e){
            System.out.println("can not divide");
        }
        
    }
}
