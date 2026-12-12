import java.util.ArrayList;
import java.util.List;

public class RoundTable {

    public static int[] seatKnights(int n, boolean[][] friends) {
        if (n < 3) {
            throw new IllegalArgumentException("n must be greater than 2");
        }
        checkInput(n, friends);

        int[] friendMask = new int[n];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                if (friends[i][j]) {
                    friendMask[i] |= (1 << j);
                }
            }
        }

        int all = (1 << n) - 1;
        int[] dp = new int[1 << n];
        dp[1] = 1;

        for (int set = 1; set <= all; set++) {
            if ((set & 1) == 0 || dp[set] == 0) {
                continue;
            }
            int ends = dp[set];
            while (ends != 0) {
                int last = Integer.numberOfTrailingZeros(ends);
                ends -= (1 << last);

                int canAdd = friendMask[last] & ~set;
                while (canAdd != 0) {
                    int next = Integer.numberOfTrailingZeros(canAdd);
                    canAdd -= (1 << next);
                    dp[set | (1 << next)] |= (1 << next);
                }
            }
        }

        int lastKnight = -1;
        for (int k = 0; k < n; k++) {
            if ((dp[all] & (1 << k)) != 0 && friends[k][0]) {
                lastKnight = k;
                break;
            }
        }
        if (lastKnight == -1) {
            return new int[0];
        }

        int[] seating = new int[n];
        int pos = n - 1;
        int set = all;
        int current = lastKnight;
        seating[pos] = current;
        pos--;

        while (set != 1) {
            int before = set & ~(1 << current);
            int prev = -1;
            for (int k = 0; k < n; k++) {
                if ((dp[before] & (1 << k)) != 0 && friends[k][current]) {
                    prev = k;
                    break;
                }
            }
            seating[pos] = prev;
            pos--;
            set = before;
            current = prev;
        }
        return seating;
    }

    private static void checkInput(int n, boolean[][] friends) {
        if (n > 30) {
            throw new IllegalArgumentException("n is too big (max 30)");
        }
        if (friends.length != n) {
            throw new IllegalArgumentException("friends must be n x n");
        }
        for (int i = 0; i < n; i++) {
            if (friends[i].length != n) {
                throw new IllegalArgumentException("friends must be n x n");
            }
            if (friends[i][i]) {
                throw new IllegalArgumentException("a knight can't be his own friend");
            }
            int count = 0;
            for (int j = 0; j < n; j++) {
                if (friends[i][j] != friends[j][i]) {
                    throw new IllegalArgumentException("friendship must be mutual");
                }
                if (friends[i][j]) {
                    count++;
                }
            }
            if (count * 2 < n) {
                throw new IllegalArgumentException("knight " + i + " has less than n/2 friends");
            }
        }
    }

    public static boolean isValidSeating(int n, boolean[][] friends, int[] seating) {
        if (seating.length != n) {
            return false;
        }
        boolean[] seen = new boolean[n];
        for (int k : seating) {
            if (k < 0 || k >= n || seen[k]) {
                return false;
            }
            seen[k] = true;
        }
        for (int i = 0; i < n; i++) {
            int a = seating[i];
            int b = seating[(i + 1) % n];
            if (!friends[a][b]) {
                return false;
            }
        }
        return true;
    }

    static boolean[][] matrix(int n, int[][] enemies) {
        boolean[][] friends = new boolean[n][n];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                friends[i][j] = (i != j);
            }
        }
        for (int[] pair : enemies) {
            friends[pair[0]][pair[1]] = false;
            friends[pair[1]][pair[0]] = false;
        }
        return friends;
    }

    static final String[] TITLES = {
        "Test 1: 4 knights, two enemy pairs (0-2, 1-3)",
        "Test 2: 6 knights, each has 2 enemies (n/2 = 3 friends)",
        "Test 3: 8 knights, knights 0 and 1 have only n/2 = 4 friends",
    };

    static final int[] SIZES = {4, 6, 8};

    static final int[][][] ENEMIES = {
        {{0, 2}, {1, 3}},
        {{0, 1}, {0, 2}, {1, 3}, {2, 4}, {3, 5}, {4, 5}},
        {{0, 1}, {0, 2}, {0, 3}, {1, 4}, {1, 5}, {2, 6}, {3, 7}, {6, 7}},
    };

    static String runTest(int t) {
        int n = SIZES[t];
        boolean[][] friends = matrix(n, ENEMIES[t]);
        StringBuilder out = new StringBuilder();
        out.append("============================================================\n");
        out.append(TITLES[t]).append("\n");

        for (int i = 0; i < n; i++) {
            List<Integer> enemies = new ArrayList<>();
            for (int j = 0; j < n; j++) {
                if (j != i && !friends[i][j]) {
                    enemies.add(j);
                }
            }
            out.append("  knight ").append(i).append(": enemies ").append(enemies).append("\n");
        }

        int[] seating = seatKnights(n, friends);
        out.append("  seating: ");
        for (int k : seating) {
            out.append(k).append(" -> ");
        }
        out.append(seating[0]).append("\n");
        out.append("  valid: ").append(isValidSeating(n, friends, seating)).append("\n");
        return out.toString();
    }

    public static void main(String[] args) {
        for (int t = 0; t < TITLES.length; t++) {
            System.out.print(runTest(t));
        }
    }
}
