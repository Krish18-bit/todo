public class areacalculator {
    int area(int side){
        return side*side;
    }
    int area(int length , int breadth){
        return length*breadth;
    }
    double area(double radius){
        return 3.14*radius*radius;
    }
    public static void main(String [] args){
        areacalculator a = new areacalculator();
        System.out.println("area of square :"+a.area(5));
         System.out.println("area of rectangle :"+a.area(25,2));
          System.out.println("area of circle :"+a.area(5.0));
    }
    
}
