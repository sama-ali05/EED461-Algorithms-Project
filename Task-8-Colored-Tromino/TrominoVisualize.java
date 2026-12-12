import java.awt.*;
import java.awt.image.BufferedImage;
import java.util.List;

public class TrominoVisualize {

    static final Color[] COLORS = {
        new Color(0xE0574F), new Color(0x4CAF6A), new Color(0x3F7FD6)
    };

    public static void main(String[] args) throws Exception {
        for (int t = 0; t < ColoredTromino.TITLES.length; t++) {
            int n = ColoredTromino.CASES[t][0];
            int row = ColoredTromino.CASES[t][1];
            int col = ColoredTromino.CASES[t][2];

            BufferedImage output = Draw.console(ColoredTromino.runTest(t, n <= 2));
            BufferedImage picture = drawBoard(n, row, col, ColoredTromino.TITLES[t]);
            Draw.save(Draw.sideBySide(output, picture), "outputs/task8_test" + (t + 1) + ".png");
        }
        System.out.println("pictures saved in outputs/");
    }

    static BufferedImage drawBoard(int n, int missingRow, int missingCol, String title) {
        int size = 1 << n;
        int cell = Math.max(24, 480 / size);
        int top = 40, pad = 12;

        List<ColoredTromino.Tromino> tiles = ColoredTromino.tileTromino(n, missingRow, missingCol);
        int[][] grid = ColoredTromino.toGrid(n, tiles);

        BufferedImage img = new BufferedImage(size * cell + 2 * pad, size * cell + top + pad, BufferedImage.TYPE_INT_RGB);
        Graphics2D g = img.createGraphics();
        Draw.smooth(g);
        g.setColor(Color.WHITE);
        g.fillRect(0, 0, img.getWidth(), img.getHeight());

        g.setColor(Color.BLACK);
        g.setFont(new Font(Font.SANS_SERIF, Font.PLAIN, 15));
        g.drawString(title, pad, 26);

        for (int r = 0; r < size; r++) {
            for (int c = 0; c < size; c++) {
                if (grid[r][c] < 0) {
                    g.setColor(new Color(0x222222));
                } else {
                    g.setColor(COLORS[tiles.get(grid[r][c]).color]);
                }
                g.fillRect(pad + c * cell, top + r * cell, cell, cell);
            }
        }

        g.setColor(Color.BLACK);
        g.setStroke(new BasicStroke(size <= 8 ? 3f : 2f));
        for (int r = 0; r < size; r++) {
            for (int c = 0; c < size; c++) {
                int x = pad + c * cell;
                int y = top + r * cell;
                if (c + 1 < size && grid[r][c] != grid[r][c + 1]) {
                    g.drawLine(x + cell, y, x + cell, y + cell);
                }
                if (r + 1 < size && grid[r][c] != grid[r + 1][c]) {
                    g.drawLine(x, y + cell, x + cell, y + cell);
                }
            }
        }
        g.drawRect(pad, top, size * cell, size * cell);

        g.setColor(Color.WHITE);
        g.setFont(new Font(Font.SANS_SERIF, Font.BOLD, Math.max(12, cell / 2)));
        g.drawString("X", pad + missingCol * cell + cell / 2 - cell / 6, top + missingRow * cell + cell / 2 + cell / 6);
        g.dispose();
        return img;
    }
}
