import math

def f1(x, y): return x**2 + x*y - 10
def f2(x, y): return y + 3*x*y**2 - 57

def secant(x0, y0, eps):
    print("\n==============================")
    print("Metode Secant")
    print("==============================")
    print(f"{'Iter':<6}{'x':<12}{'y':<12}{'Δx':<12}{'Δy':<12}")
    print("-" * 54)
    h = 1e-4

    for i in range(1, 101):  # mulai dari 1 agar selalu tampil minimal 1 iterasi
        f1x = (f1(x0+h, y0) - f1(x0, y0)) / h
        f1y = (f1(x0, y0+h) - f1(x0, y0)) / h
        f2x = (f2(x0+h, y0) - f2(x0, y0)) / h
        f2y = (f2(x0, y0+h) - f2(x0, y0)) / h

        detJ = f1x*f2y - f1y*f2x
        dx = (-f1(x0, y0)*f2y + f2(x0, y0)*f1y) / detJ
        dy = (-f1x*f2(x0, y0) + f2x*f1(x0, y0)) / detJ

        x1, y1 = x0 + dx, y0 + dy
        print(f"{i:<6}{x1:<12.6f}{y1:<12.6f}{abs(dx):<12.6f}{abs(dy):<12.6f}")

        if abs(dx) < eps and abs(dy) < eps:
            print(f"\nKonvergen pada iterasi ke-{i}: x={x1:.6f}, y={y1:.6f}")
            return
        x0, y0 = x1, y1

    print("\nTidak konvergen.")

if __name__ == "__main__":
    secant(1.5, 3.5, 1e-6)
