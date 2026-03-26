public class student {
    int rn ;
    String name ;
    student(int rn,String name)
    {
        System.out.println("roll no ="+rn+ "\nname = "+name);
    }
    public static void main(String[] args)
    {
        student s = new student(18,"krishna");
    }
    
}
