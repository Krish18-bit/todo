class vehicle {
    int speed;
    
    void showspeed(){
        System.out.println("the speed of vehicle is "+speed);
    }
    
}
class car extends vehicle{

    void gear(){
        System.out.println("the gear has shifted");
    }
    public static void main(String[] args){
        car c = new car();
        c.speed = 200;
        c.showspeed();
        c.gear();
    }
}