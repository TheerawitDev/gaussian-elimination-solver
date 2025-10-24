# Gaussian Elimination Solver

A simple Python program that performs Gaussian elimination on an augmented matrix to solve systems of linear equations.  
It reads matrix data from a text file, shows each elimination step, and outputs the final simplified solution.

## Usage
1. Place your matrix file (e.g. `gauss11.txt`) in the project folder.
2. Edit the file path in the script:
   ```python
   filename = 'C:/path/to/gauss11.txt'
````

3. Run the program:

   ```bash
   python gaussian_elimination_solver.py
   ```

## Example Input

```
2 1 -1 8
-3 -1 2 -11
-2 1 2 -3
```

## Example Output

```
a = 2
b = 3
c = -1
```
