import java.util.Random;

public class RoundTableStressTest {

    public static void main(String[] args) {
        Random random = new Random(1);
        int tested = 0;

        for (int n = 3; n <= 18; n++) {
            for (int k = 0; k < 20; k++) {
                boolean[][] friends = randomTable(n, random);
                int[] seating = RoundTable.seatKnights(n, friends);
                if (!RoundTable.isValidSeating(n, friends, seating)) {
                    throw new AssertionError("failed for n = " + n);
                }
                tested++;
            }
        }
        System.out.println("Task 5: " + tested + " random tables checked, all valid");

        int n = 20;
        boolean[][] friends = randomTable(n, random);
        long start = System.nanoTime();
        int[] seating = RoundTable.seatKnights(n, friends);
        double seconds = (System.nanoTime() - start) / 1e9;
        System.out.printf("n = 20: valid = %b, time = %.3f s%n",
                RoundTable.isValidSeating(n, friends, seating), seconds);
    }

    static boolean[][] randomTable(int n, Random random) {
        boolean[][] friends;
        do {
            friends = new boolean[n][n];
            for (int i = 0; i < n; i++) {
                for (int j = i + 1; j < n; j++) {
                    if (random.nextDouble() < 0.55) {
                        friends[i][j] = true;
                        friends[j][i] = true;
                    }
                }
            }
        } while (!enoughFriends(n, friends));
        return friends;
    }

    static boolean enoughFriends(int n, boolean[][] friends) {
        for (int i = 0; i < n; i++) {
            int count = 0;
            for (int j = 0; j < n; j++) {
                if (friends[i][j]) {
                    count++;
                }
            }
            if (count * 2 < n) {
                return false;
            }
        }
        return true;
    }
}
