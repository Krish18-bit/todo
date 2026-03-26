import java.awt.Color;
import java.awt.FlowLayout;
import java.awt.Graphics;
import java.awt.Image;

import javax.swing.ImageIcon;
import javax.swing.JButton;
import javax.swing.JFrame;
import javax.swing.JPanel;

import java.awt.event.*;

public class launchpage implements ActionListener{
    JFrame frame = new JFrame();
    JButton button = new JButton();
    

    public launchpage()
    {
        bg panel = new bg("aot.jpg");
        panel.setLayout(null);


        button.setBounds(500,500,150,50);
        button.setText("submit");
        button.setFocusable(false);
        button.addActionListener(this);
        panel.add(button);

        
        frame.setContentPane(panel);
        frame.setSize(500, 500);
        frame.setTitle("Launch Page");
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        frame.setVisible(true);
    }
    @Override
    public void actionPerformed(ActionEvent e){
        if(e.getSource() == button){
            frame.dispose();
            page p = new page();
        }
    }
    
    
}
class bg extends JPanel{
    private Image b;
    public bg(String path){
        b = new ImageIcon(path).getImage();
    }
    
    @Override
    protected void paintComponent(Graphics g) {
      
        super.paintComponent(g);
        g.drawImage(b, 0, 0,getWidth(),getHeight(),this);
    }
}
