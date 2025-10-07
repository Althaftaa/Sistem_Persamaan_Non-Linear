import math

def f1(x, y): return x**2 + x*y - 10
def f2(x, y): return y + 3*x*y**2 - 57

def newton(x0, y0, eps):
    print("\n==============================")
    print("Metode Newton–Raphson")
    print("==============================")
    print(f"{'Iter':<6}{'x':<12}{'y':<12}{'Δx':<12}{'Δy':<12}")
    print("-" * 54)

    for i in range(1, 101):  # mulai dari 1 agar selalu tampil minimal 1 iterasi
        # Hitung Jacobian
        J = [[2*x0 + y0, x0], [3*y0**2, 1 + 6*x0*y0]]
        detJ = J[0][0]*J[1][1] - J[0][1]*J[1][0]
        fx = [f1(x0, y0), f2(x0, y0)]
        dx = (-fx[0]*J[1][1] + fx[1]*J[0][1]) / detJ
        dy = (-J[0][0]*fx[1] + J[1][0]*fx[0]) / detJ

        x1, y1 = x0 + dx, y0 + dy
        print(f"{i:<6}{x1:<12.6f}{y1:<12.6f}{abs(dx):<12.6f}{abs(dy):<12.6f}")

        if abs(dx) < eps and abs(dy) < eps:
            print(f"\nKonvergen pada iterasi ke-{i}: x={x1:.6f}, y={y1:.6f}")
            return
        x0, y0 = x1, y1

    print("\nTidak konvergen.")

if __name__ == "__main__":
    newton(1.5, 3.5, 1e-6)

