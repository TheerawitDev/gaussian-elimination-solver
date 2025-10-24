import math

def readMat(fn):
    m = []
    with open(fn) as fp:
        for line in fp:
            m.append(line.strip().split(' '))
    return m

def printMat(m):
    for row in m:
        print(''.join(f'{val:>8}' for val in row))
    print()

def cal(x):
    x = float(x)
    x = round(x, 6)

    if abs(x - round(x)) < 1e-6:
        return str(int(round(x)))

    for den in range(2, 1001):
        num = round(x * den)
        if abs(x - (num / den)) < 1e-6:
            gcd = math.gcd(int(num), den)
            num = int(num / gcd)
            den = int(den / gcd)
            return str(num) if den == 1 else f"{num}/{den}"

    scale = 1_000_000
    num = int(round(x * scale))
    gcd = math.gcd(num, scale)
    num //= gcd
    den = scale // gcd
    return str(num) if den == 1 else f"{num}/{den}"

def main():
    filename = input("Enter filename: ")
    matrix = readMat(filename)

    row = len(matrix)
    column = len(matrix[0])
    fakematrix = [r[:] for r in matrix]

    print("Augmented Matrix:")
    printMat(fakematrix)

    for x in range(row):
        setzero = False

        for y in range(row):
            if setzero:
                factor = float(matrix[y][x])
                if factor != 0:
                    temp = [cal(factor * float(i)) for i in matrix[x]]
                    matrix[y] = [float(j) - factor * float(i)
                                 for i, j in zip(matrix[x], matrix[y])]
                    fakematrix[y] = [cal(v) for v in matrix[y]]

                    print(f"R{x + 1}' -> ({cal(factor)}) * R{x + 1} [{', '.join(temp)}]")
                    print(f"R{y + 1} ==> R{y + 1} - R{x + 1}'")
                    printMat(fakematrix)

            if y == x:
                pivot = float(matrix[x][x])
                print(f"R{x + 1} => R{x + 1} / ({cal(pivot)})")
                matrix[x] = [float(i) / pivot for i in matrix[x]]
                fakematrix[x] = [cal(v) for v in matrix[x]]
                setzero = True
                printMat(fakematrix)

    print("Result from Gaussian Elimination:")
    printMat(fakematrix)

    print("After Back-Substitution:")
    n = row
    last = column - 1
    sol = [0] * n

    for i in range(n - 1, -1, -1):
        value = matrix[i][last]
        for j in range(i + 1, n):
            value -= matrix[i][j] * sol[j]
        sol[i] = value / matrix[i][i]

    letters = [chr(i) for i in range(97, 123)]

    for i in range(n):
        print(f"{letters[i]} = {cal(sol[i])}")

if __name__ == "__main__":
    main()
