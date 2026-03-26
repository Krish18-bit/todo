import java.util.*;
public class prime {

    
    int i,j;
    
    public boolean check(int i)
    { 
        for(j=2;j<i;j++)
        {
            if(i%j==0)
            {
                return false;
                
            }
        }
        return true;
    }
    public static void main(String [] args){
        int n;
        prime p = new prime();
        for(n = 2;n < 100; n++){

        if(p.check(n)){
            System.out.println(n);
        }
       
        }}
}

