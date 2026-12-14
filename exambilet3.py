import math

def f(x):
    return x**2 - 2

def secant_method(x0, x1, iterations):
    for step in range(1, iterations + 1):
        diff_f = f(x1) - f(x0)

        if abs(diff_f) < 1e-12:
            print("Ошибка: слишком маленькая разность f(x1) - f(x0)")
            break
        
        x_next = x1 - f(x1) * (x1 - x0) / diff_f
        print(f"Шаг {step}: x = {x_next:.6f} (знаменатель = {diff_f:.6f})")

        x0 = x1
        x1 = x_next

    return x1

exact_root = math.sqrt(2)

start_pairs = [(1, 2), (1, 1.001)]

for x0, x1 in start_pairs:
    print(f"Начальные точки: x0 = {x0}, x1 = {x1}")
    approx_root = secant_method(x0, x1, 2)

    rel_error = abs(approx_root - exact_root) / exact_root
    print(f"Результат: {approx_root:.6f}")
    print(f"Относительнвя погрешность: {rel_error:.2%}\n")
        
