import java.awt.Color;

import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JPanel;

public class page {
    JFrame frame = new JFrame();
    JPanel panel = new JPanel();
    JLabel label = new JLabel();


    page(){
    
    
    label.setText("fuck..");
    
     label.setHorizontalTextPosition(JLabel.CENTER);
    label.setVerticalTextPosition(JLabel.BOTTOM);
  
    label.setForeground(Color.DARK_GRAY);
    label.setBackground(Color.CYAN);
    label.setOpaque(true);
    
    
    label.setVerticalAlignment(JLabel.CENTER);
    label.setHorizontalAlignment(JLabel.CENTER);
    label.setBounds(0,0,500,500);



        frame.setSize(500,500);
        frame.setTitle("launch page");
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
       
        frame.setBackground(Color.WHITE);
        frame.add(panel);
        frame.add(label);
        frame.setVisible(true);


    }
    
}
