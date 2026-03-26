import java.util.*;
class Fibo
{
	public static void main(String args[])
	{ 	Scanner s = new Scanner(System.in);
		int num,f3;
		int f1 = 0,f2=1;

		System.out.println("enter an no :");
		num = s.nextInt();
		System.out.println("the fibbonaci series = ");
		System.out.println(f1);
		System.out.println(f2);
		f3 = f1+f2;
		while(f3 <= num){
			System.out.println(f3);
			f1 = f2;
			f2 = f3;
			f3 = f1 +f2;

		}

		}
}