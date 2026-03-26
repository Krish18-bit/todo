import operation.MathOps;

public class math{ 
    public static void main(String[] args) {
        int x = 20, y = 5;
        MathOps m = new MathOps();
        System.out.println("Add: " + m.add(x, y));
        System.out.println("Sub: " + m.sub(x, y));
        System.out.println("Mul: " + m.multiply(x, y));
        
    }
}
