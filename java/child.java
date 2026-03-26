class parent{
    parent(String n){
        System.out.println("i am parent ");
    }
    parent(){
        System.out.println("parent ");
    }
    void show(){
        System.out.println("method in parent");
    }
}
public class child extends parent{
    child(){
        super();
        System.out.println("i am child");
    }
    @Override
    void show(){
        super.show();
        System.out.println("hello");
    }
    public static void main(String [] args){
        child c = new child();
        c.show();
    }
    
}
