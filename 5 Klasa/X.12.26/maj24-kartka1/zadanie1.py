# A = [[],[0,1,1,1], [0,0,1,0], [0,1,1,1]]
# A = [[0], [0,1,1,1], [0,0,0,1], [0,1,1,1], [0,1,0,0], [0,1,1,1]]
# A = [[1,0,1,1,1],[1,1,1,1,1],[1,1,1,1,1],[1,1,1,0,1],[1,1,1,1,1]]
A = [[1,0,0,0],[1,1,0,0],[0,1,1,0],[0,0,1,1]]

def plansza(n, m):
    P = [[False for _ in range(m)] for _ in range(n)]
    P[0][0] = True

    for i in range(n):
        for j in range(m):
            if A[i][j] == 0:
                P[i][j] = False
            elif i == 0 and j != 0:
                P[i][j] = P[i][j - 1]
            elif i != 0 and j == 0:
                P[i][j] = P[i - 1][j]
            elif i != 0 and j != 0:
                P[i][j] = P[i][j - 1] or P[i - 1][j]

    return P[n - 1][m - 1]

print(plansza(4,4))

