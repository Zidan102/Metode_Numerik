def f(x):
    return 5*x - 70

def regula_falsi(a, b, tol=1e-6, max_iter=50):
    if f(a) * f(b) > 0:
        print("Interval tidak valid. f(a) dan f(b) harus berbeda tanda.")
        return None
    
    for i in range(max_iter):
        X_r = (a * f(b) - b * f(a)) / (f(b) - f(a))
        f_r = f(X_r)
        
        print(f"Iterasi {i+1}: a={a:.4f}, b={b:.4f}, X_r={X_r:.6f}, f(x_r)={f_r:.6f}")
        
        if abs(f_r) < tol:
            print("\nAkar ditemukan!")
            return X_r
        
        if f(a) * f_r < 0:
            b = X_r
        else:
            a = X_r
    
    print("\nMaksimum iterasi tercapai.")
    return X_r

a = float(input("Masukkan batas bawah (a): "))
b = float(input("Masukkan batas atas (b): "))

akar = regula_falsi(a, b)
print(f"\nAkar (X optimal) ≈ {akar:.4f} kg/ha")