public class calculator {
    int add(int a,int b){
        return (a+b);
    }
    int add(int a,int b,int c){
        return (a+b+c);
    }
    float add(float a,float b){
        return (a+b);
    }
    public static void main(String []args){
        calculator c = new calculator();
        System.out.println(c.add(1,5));
        System.out.println(c.add(1,5,6));
        System.out.println(c.add(1.0f,2.0f));
    }
}
