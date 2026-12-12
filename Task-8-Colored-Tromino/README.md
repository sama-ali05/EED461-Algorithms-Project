# Task 8 – Colored Tromino Tiling (Divide and Conquer)

Plain Java 17+, no libraries.

| File | What it is |
|---|---|
| `src/ColoredTromino.java` | `List<Tromino> tileTromino(int n, int missingRow, int missingCol)` – divide and conquer tiling + 3-colouring. `main` runs the 3 report test cases. |
| `src/TrominoStressTest.java` | Checks every missing square on boards 4×4 to 64×64 (5,456 boards). |
| `src/TrominoVisualize.java` | Saves each test's output picture in `outputs/`. |
| `src/Draw.java` | Picture helpers. |
| `outputs/` | Output screenshots of the 3 test cases. |

Run from this folder:

```
javac -d out src/*.java
java -cp out ColoredTromino
java -cp out TrominoStressTest
java -cp out TrominoVisualize
```
