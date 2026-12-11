def tileDominoes(n: int, missing1: tuple[int, int], missing2: tuple[int, int]):
    """
    Solves the Domino Tiling problem using Brute Force (exhaustive backtracking).
    Finds one valid tiling of an n x n board with two missing squares, if possible.
    """
  
    if (missing1[0] + missing1[1]) % 2 == (missing2[0] + missing2[1]) % 2:
        return False, []

   
    visited = [[False] * n for _ in range(n)]
    visited[missing1[0]][missing1[1]] = True
    visited[missing2[0]][missing2[1]] = True

    dominoes = []

    def backtrack():
       
        r, c = -1, -1
        for i in range(n):
            for j in range(n):
                if not visited[i][j]:
                    r, c = i, j
                    break
            if r != -1:
                break

     
        if r == -1:
            return True

       
        if c + 1 < n and not visited[r][c + 1]:
            visited[r][c] = True
            visited[r][c + 1] = True
            dominoes.append(((r, c), (r, c + 1)))

            if backtrack():
                return True

          
            dominoes.pop()
            visited[r][c] = False
            visited[r][c + 1] = False

        
        if r + 1 < n and not visited[r + 1][c]:
            visited[r][c] = True
            visited[r + 1][c] = True
            dominoes.append(((r, c), (r + 1, c)))

            if backtrack():
                return True

           
            dominoes.pop()
            visited[r][c] = False
            visited[r + 1][c] = False

        return False

    possible = backtrack()
    return possible, dominoes



if __name__ == "__main__":
    
    possible1, result1 = tileDominoes(4, (0, 0), (3, 2))
    print("Test Case 1 (4x4, missing (0,0) and (3,2)):")
    print("Possible:", possible1)
    print("Dominoes:", result1, "\n")

    
    possible2, result2 = tileDominoes(2, (0, 0), (1, 1))
    print("Test Case 2 (2x2, missing (0,0) and (1,1)):")
    print("Possible:", possible2)
    print("Dominoes:", result2, "\n")

    
    possible3, result3 = tileDominoes(3, (0, 1), (1, 1))
    print("Test Case 3 (3x3, missing (0,1) and (1,1)):")
    print("Possible:", possible3)
    print("Dominoes:", result3)