public class rectangles {
    float length;
    float width;
    void setdata(float l,float w){
        length = l;
        width = w;

    }
    void calculateArea(){
        float a = length*width;
        System.out.println("area ="+a);
    }
    void calculatePerimeter(){
        float p = 2*(length + width);
        System.out.println("perimeter = "+p);
    }
    public static void main(String [] args){
        rectangles r = new rectangles();
        r.setdata(10,15);
        r.calculateArea();
        r.calculatePerimeter();

    }
}
