class shape{
     void draw(){
        System.out.println("drawing  a shape");
     }
}
class circle extends shape {
    void draw(){
        System.out.println("drawing a circle");
    }
    public static void main(String [] args){
        circle c = new circle();
        c.draw();
    }
}
