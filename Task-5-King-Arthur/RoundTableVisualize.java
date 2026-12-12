import java.awt.*;
import java.awt.image.BufferedImage;

public class RoundTableVisualize {

    public static void main(String[] args) throws Exception {
        for (int t = 0; t < RoundTable.TITLES.length; t++) {
            int n = RoundTable.SIZES[t];
            boolean[][] friends = RoundTable.matrix(n, RoundTable.ENEMIES[t]);
            int[] seating = RoundTable.seatKnights(n, friends);

            BufferedImage output = Draw.console(RoundTable.runTest(t));
            BufferedImage picture = drawTable(n, seating, RoundTable.TITLES[t]);
            Draw.save(Draw.sideBySide(output, picture), "outputs/task5_test" + (t + 1) + ".png");
        }
        System.out.println("pictures saved in outputs/");
    }

    static BufferedImage drawTable(int n, int[] seating, String title) {
        int width = 560, height = 560;
        int cx = width / 2, cy = height / 2 + 20, radius = 200;

        BufferedImage img = new BufferedImage(width, height, BufferedImage.TYPE_INT_RGB);
        Graphics2D g = img.createGraphics();
        Draw.smooth(g);
        g.setColor(Color.WHITE);
        g.fillRect(0, 0, width, height);

        g.setColor(Color.BLACK);
        g.setFont(new Font(Font.SANS_SERIF, Font.PLAIN, 15));
        g.drawString(title, 12, 24);
        g.drawString("(green line = neighbours, all are friends)", 12, 44);

        g.setColor(new Color(0xC9A36B));
        g.fillOval(cx - 120, cy - 120, 240, 240);
        g.setColor(new Color(0x7A5A2E));
        g.setStroke(new BasicStroke(4f));
        g.drawOval(cx - 120, cy - 120, 240, 240);

        int[] x = new int[n];
        int[] y = new int[n];
        for (int k = 0; k < n; k++) {
            double angle = Math.PI / 2 - 2 * Math.PI * k / n;
            x[k] = cx + (int) Math.round(radius * Math.cos(angle));
            y[k] = cy - (int) Math.round(radius * Math.sin(angle));
        }

        g.setColor(new Color(0x4CAF6A));
        g.setStroke(new BasicStroke(5f));
        for (int k = 0; k < n; k++) {
            int next = (k + 1) % n;
            g.drawLine(x[k], y[k], x[next], y[next]);
        }

        g.setFont(new Font(Font.SANS_SERIF, Font.BOLD, 20));
        for (int k = 0; k < n; k++) {
            g.setColor(new Color(0x3F7FD6));
            g.fillOval(x[k] - 26, y[k] - 26, 52, 52);
            g.setColor(Color.WHITE);
            g.setStroke(new BasicStroke(3f));
            g.drawOval(x[k] - 26, y[k] - 26, 52, 52);
            g.drawString(String.valueOf(seating[k]), x[k] - 6, y[k] + 7);
        }
        g.dispose();
        return img;
    }
}
