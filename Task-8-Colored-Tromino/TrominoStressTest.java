import java.util.List;

public class TrominoStressTest {

    public static void main(String[] args) {
        int checked = 0;
        for (int n = 2; n <= 6; n++) {
            int size = 1 << n;
            for (int r = 0; r < size; r++) {
                for (int c = 0; c < size; c++) {
                    List<ColoredTromino.Tromino> tiles = ColoredTromino.tileTromino(n, r, c);
                    String result = ColoredTromino.checkTiling(n, r, c, tiles);
                    if (!result.equals("valid")) {
                        throw new AssertionError(n + " " + r + " " + c + " " + result);
                    }
                    checked++;
                }
            }
        }
        System.out.println("Task 8: " + checked + " boards checked, all valid");
    }
}
