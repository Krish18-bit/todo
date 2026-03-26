import java.awt.Color;
import java.awt.Dimension;
import java.awt.Font;
import java.awt.JobAttributes;
import java.awt.LayoutManager;

import javax.swing.*;
import javax.swing.border.Border;

class gui{
public static void main (String [] args) {
    ImageIcon image = new ImageIcon("C:\\Users\\Krish\\Downloads\\BMW M4 GT3.png");
    Border border = BorderFactory.createLineBorder(Color.green,5);

   JLabel label = new JLabel();
    //label.setIcon(image);
    label.setHorizontalTextPosition(JLabel.CENTER);
    label.setVerticalTextPosition(JLabel.BOTTOM);
    label.setText("krishna rajgirwad");
    label.setForeground(Color.DARK_GRAY);
    label.setBackground(Color.CYAN);
    label.setOpaque(true);
    label.setBorder(border);
    label.setVerticalAlignment(JLabel.CENTER);
    label.setHorizontalAlignment(JLabel.CENTER);
    label.setBounds(0,0,250,293);

    JButton button = new JButton();
    button.setBounds(100,100,75,50);
    button.addActionListener(e -> System.out.println("fuck.."));
    button.setText("clik me");
    button.setFocusable(false);
    button.setForeground(Color.PINK);
    button.setBackground(Color.GRAY);
    button.setBorder(border);

    JPanel panel =new JPanel();
    panel.setBounds(0,0,500,500);
    panel.setBackground(Color.green);
    JPanel panel1 = new JPanel();
    panel1.setBounds(500, 0, 500, 500);
    panel1.setBackground(Color.MAGENTA);
    



    JFrame frame = new JFrame();
    frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
    frame.setLayout(null);
    frame.setSize(704,500);
    frame.setTitle("fuck you 💕");
    frame.setVisible(true);
    frame.add(label);
    frame.add(button);
    //frame.add(panel);
    //frame.add(panel1);

}
}