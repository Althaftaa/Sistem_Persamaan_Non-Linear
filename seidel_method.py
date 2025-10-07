import math

def f1(x, y): return x**2 + x*y - 10
def f2(x, y): return y + 3*x*y**2 - 57

def g1(x, y):
    val = (57 - y) / (3 * x)
    if val <= 0: return None
    return math.sqrt(val)

def g2(x, y):
    if y == 0: return None
    return (10 - x**2) / y

def seidel(x0, y0, eps):
    print("\nMetode Iterasi Titik Tetap - Seidel")
    print(f"{'Iter':<6}{'x':<12}{'y':<12}{'Δx':<12}{'Δy':<12}")
    print("-" * 54)
    for i in range(100):
        x1 = g1(x0, y0)
        if x1 is None:
            print(f"Iterasi ke-{i} gagal: domain tidak valid untuk g1.")
            return
        y1 = g2(x1, y0)
        if y1 is None:
            print(f"Iterasi ke-{i} gagal: domain tidak valid untuk g2.")
            return
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        print(f"{i:<6}{x1:<12.6f}{y1:<12.6f}{dx:<12.6f}{dy:<12.6f}")
        if dx < eps and dy < eps:
            print(f"\nKonvergen pada iterasi ke-{i}: x={x1:.6f}, y={y1:.6f}")
            return
        x0, y0 = x1, y1
    print("\nTidak konvergen.")

if __name__ == "__main__":
    seidel(1.5, 3.5, 1e-6)
