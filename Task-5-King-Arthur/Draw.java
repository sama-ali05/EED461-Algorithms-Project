import javax.imageio.ImageIO;
import java.awt.*;
import java.awt.image.BufferedImage;
import java.io.File;

public class Draw {

    static BufferedImage console(String text) {
        String[] lines = text.split("\n");
        int lineHeight = 20;
        int longest = 0;
        for (String line : lines) {
            longest = Math.max(longest, line.length());
        }

        BufferedImage img = new BufferedImage(longest * 9 + 30, lines.length * lineHeight + 24, BufferedImage.TYPE_INT_RGB);
        Graphics2D g = img.createGraphics();
        smooth(g);
        g.setColor(new Color(0x1E1E1E));
        g.fillRect(0, 0, img.getWidth(), img.getHeight());
        g.setColor(new Color(0xE6E6E6));
        g.setFont(new Font(Font.MONOSPACED, Font.PLAIN, 15));
        for (int i = 0; i < lines.length; i++) {
            g.drawString(lines[i], 14, 22 + i * lineHeight);
        }
        g.dispose();
        return img;
    }

    static BufferedImage sideBySide(BufferedImage left, BufferedImage right) {
        int height = Math.max(left.getHeight(), right.getHeight());
        int width = left.getWidth() + right.getWidth() + 20;
        BufferedImage img = new BufferedImage(width, height, BufferedImage.TYPE_INT_RGB);
        Graphics2D g = img.createGraphics();
        g.setColor(Color.WHITE);
        g.fillRect(0, 0, width, height);
        g.drawImage(left, 0, (height - left.getHeight()) / 2, null);
        g.drawImage(right, left.getWidth() + 20, (height - right.getHeight()) / 2, null);
        g.dispose();
        return img;
    }

    static void smooth(Graphics2D g) {
        g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
        g.setRenderingHint(RenderingHints.KEY_TEXT_ANTIALIASING, RenderingHints.VALUE_TEXT_ANTIALIAS_ON);
    }

    static void save(BufferedImage img, String path) throws Exception {
        File file = new File(path);
        file.getParentFile().mkdirs();
        ImageIO.write(img, "png", file);
    }
}
