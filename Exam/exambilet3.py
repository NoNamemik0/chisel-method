import math


def secant(f, x0, x1, eps=1e-12, max_iter=100):
  journal = []
  x_prev, x_curr = x0, x1
  f_prev, f_curr = f(x_prev), f(x_curr)

  for k in range(1, max_iter + 1):
    if f_curr - f_prev == 0:
      return x_curr, journal, "zero_denominator"
    x_new = x_curr - f_curr * (x_curr - x_prev) / (f_curr - f_prev)
    journal.append({
        "iter": k,
        "x_prev": x_prev,
        "x_curr": x_curr,
        "f_curr": f_curr,
        "x_new": x_new,
        "step": abs(x_new - x_curr),
    })
    if abs(x_new - x_curr) < eps or abs(f_curr) < eps:
      return x_new, journal, "ok"
    x_prev, f_prev = x_curr, f_curr
    x_curr = x_new
    f_curr = f(x_curr)
  return x_curr, journal, "max_iter"


def print_journal_secant(journal, title=""):
  if title:
    print(f"\n=== {title} ===")
  print(
      f"{'k':>3} | {'x_prev':>14} | {'x_curr':>14} | {'f_curr':>14} |"
      f" {'шаг':>10}"
  )
  print("-" * 70)
  for row in journal:
    print(
        f"{row['iter']:>3} | {row['x_prev']:>14.10f} |"
        f" {row['x_curr']:>14.10f} | {row['f_curr']:>14.3e} |"
        f" {row['step']:>10.2e}"
    )


f = lambda x: x**2 - 2
exact = math.sqrt(2)

root1, journal1, _ = secant(f, x0=1.0, x1=2.0, max_iter=2)
print_journal_secant(journal1, "Запуск 1: x0 = 1, x1 = 2")
print(
    f"Корень = {root1:.6f}, точный = {exact:.6f}, погрешность ="
    f" {abs(root1 - exact) / exact * 100:.2f}%"
)

root2, journal2, _ = secant(f, x0=1.0, x1=1.001, max_iter=2)
print_journal_secant(journal2, "Запуск 2: x0 = 1, x1 = 1.001")
print(
    f"Корень = {root2:.6f}, точный = {exact:.6f}, погрешность ="
    f" {abs(root2 - exact) / exact * 100:.2f}%"
)
        
