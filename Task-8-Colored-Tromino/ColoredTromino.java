import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class ColoredTromino {

    public static final int RED = 0;
    public static final int GREEN = 1;
    public static final int BLUE = 2;
    public static final String[] COLOR_NAMES = {"Red", "Green", "Blue"};

    public static class Tromino {
        public final int[][] cells;
        public final int color;

        Tromino(int[][] cells, int color) {
            this.cells = cells;
            this.color = color;
        }

        @Override
        public String toString() {
            String s = "[";
            for (int i = 0; i < 3; i++) {
                if (i > 0) {
                    s += ", ";
                }
                s += "(" + cells[i][0] + "," + cells[i][1] + ")";
            }
            return s + "]";
        }
    }

    public static List<Tromino> tileTromino(int n, int missingRow, int missingCol) {
        if (n < 2) {
            throw new IllegalArgumentException("n must be greater than 1");
        }
        int size = 1 << n;
        if (missingRow < 0 || missingRow >= size || missingCol < 0 || missingCol >= size) {
            throw new IllegalArgumentException("missing square is outside the board");
        }
        List<Tromino> tiles = new ArrayList<>();
        tile(0, 0, size, missingRow, missingCol, tiles);
        return tiles;
    }

    private static void tile(int top, int left, int size, int holeRow, int holeCol, List<Tromino> tiles) {
        if (size == 2) {
            int[][] cells = new int[3][];
            int k = 0;
            for (int i = 0; i < 2; i++) {
                for (int j = 0; j < 2; j++) {
                    int r = top + i;
                    int c = left + j;
                    if (r != holeRow || c != holeCol) {
                        cells[k] = new int[]{r, c};
                        k++;
                    }
                }
            }
            int color = (top / 2 + left / 2) % 2;
            tiles.add(new Tromino(cells, color));
            return;
        }

        int half = size / 2;
        int midRow = top + half;
        int midCol = left + half;

        int[][] quarterStart = {
            {top, left}, {top, midCol}, {midRow, left}, {midRow, midCol}
        };
        int[][] centerCell = {
            {midRow - 1, midCol - 1}, {midRow - 1, midCol}, {midRow, midCol - 1}, {midRow, midCol}
        };

        int[][] quarterHole = new int[4][];
        int[][] middle = new int[3][];
        int k = 0;

        for (int q = 0; q < 4; q++) {
            int qr = quarterStart[q][0];
            int qc = quarterStart[q][1];
            boolean holeInside = holeRow >= qr && holeRow < qr + half
                    && holeCol >= qc && holeCol < qc + half;
            if (holeInside) {
                quarterHole[q] = new int[]{holeRow, holeCol};
            } else {
                middle[k] = centerCell[q];
                k++;
                quarterHole[q] = centerCell[q];
            }
        }
        tiles.add(new Tromino(middle, BLUE));

        for (int q = 0; q < 4; q++) {
            tile(quarterStart[q][0], quarterStart[q][1], half, quarterHole[q][0], quarterHole[q][1], tiles);
        }
    }

    public static int[][] toGrid(int n, List<Tromino> tiles) {
        int size = 1 << n;
        int[][] grid = new int[size][size];
        for (int[] row : grid) {
            Arrays.fill(row, -1);
        }
        for (int t = 0; t < tiles.size(); t++) {
            for (int[] cell : tiles.get(t).cells) {
                grid[cell[0]][cell[1]] = t;
            }
        }
        return grid;
    }

    public static String checkTiling(int n, int missingRow, int missingCol, List<Tromino> tiles) {
        int size = 1 << n;
        if (tiles.size() != (size * size - 1) / 3) {
            return "wrong number of trominoes";
        }

        boolean[][] used = new boolean[size][size];
        for (Tromino t : tiles) {
            int minR = size, maxR = -1, minC = size, maxC = -1;
            for (int[] cell : t.cells) {
                int r = cell[0], c = cell[1];
                if (used[r][c] || (r == missingRow && c == missingCol)) {
                    return "overlap or covers the missing square at " + r + "," + c;
                }
                used[r][c] = true;
                minR = Math.min(minR, r);
                maxR = Math.max(maxR, r);
                minC = Math.min(minC, c);
                maxC = Math.max(maxC, c);
            }
            if (maxR - minR != 1 || maxC - minC != 1) {
                return "not an L-tromino: " + t;
            }
        }

        int[][] grid = toGrid(n, tiles);
        for (int r = 0; r < size; r++) {
            for (int c = 0; c < size; c++) {
                int a = grid[r][c];
                if (a < 0) {
                    continue;
                }
                if (c + 1 < size) {
                    int b = grid[r][c + 1];
                    if (b >= 0 && a != b && tiles.get(a).color == tiles.get(b).color) {
                        return "same colour touching at " + r + "," + c;
                    }
                }
                if (r + 1 < size) {
                    int b = grid[r + 1][c];
                    if (b >= 0 && a != b && tiles.get(a).color == tiles.get(b).color) {
                        return "same colour touching at " + r + "," + c;
                    }
                }
            }
        }
        return "valid";
    }

    static final String[] TITLES = {
        "Test 1: 4 x 4 board (n = 2), missing square (0, 0)",
        "Test 2: 8 x 8 board (n = 3), missing square (5, 2)",
        "Test 3: 16 x 16 board (n = 4), missing square (7, 8)",
    };

    static final int[][] CASES = {{2, 0, 0}, {3, 5, 2}, {4, 7, 8}};

    static String runTest(int t, boolean showTiles) {
        int n = CASES[t][0];
        int row = CASES[t][1];
        int col = CASES[t][2];
        List<Tromino> tiles = tileTromino(n, row, col);

        StringBuilder out = new StringBuilder();
        out.append("============================================================\n");
        out.append(TITLES[t]).append("\n");
        if (showTiles) {
            for (int i = 0; i < tiles.size(); i++) {
                Tromino tr = tiles.get(i);
                out.append(String.format("  tile %2d: %-5s %s%n", i, COLOR_NAMES[tr.color], tr));
            }
        }

        out.append("  board (letter = colour, X = missing square):\n");
        int[][] grid = toGrid(n, tiles);
        for (int[] line : grid) {
            out.append("   ");
            for (int id : line) {
                char ch = (id < 0) ? 'X' : "RGB".charAt(tiles.get(id).color);
                out.append(' ').append(ch);
            }
            out.append("\n");
        }
        out.append("  trominoes: ").append(tiles.size())
           .append("   check: ").append(checkTiling(n, row, col, tiles)).append("\n");
        return out.toString();
    }

    public static void main(String[] args) {
        for (int t = 0; t < TITLES.length; t++) {
            System.out.print(runTest(t, CASES[t][0] <= 3));
        }
    }
}
