
from methods import bisection, false_position
import math
import csv

problems = {
    "P1": (lambda x: x**3 - 5*x**2 + 11*x - 15, 1.5, 5),
    "P2": (lambda x: math.exp(-x) - 3*x, 0, 1),
    "P3": (lambda x: (x - 3)**3, 2, 4.5),
    "P4": (lambda x: math.atan(x - 3), -1, 9)
}

with open("results.csv", "w", newline="") as results_file, \
     open("steps.csv", "w", newline="") as steps_file:

    results_writer = csv.writer(results_file)
    steps_writer = csv.writer(steps_file)

    results_writer.writerow([
        "problem", "method", "root", "iterations",
        "final_step", "residual", "status"
    ])

    steps_writer.writerow([
        "problem", "method", "iteration", "step"
    ])

    for name, (f, a, b) in problems.items():

        for method_name, method in [
            ("Bisection", bisection),
            ("False Position", false_position)
        ]:
            root, iterations, final_step, residual, status, steps = method(f, a, b)

            results_writer.writerow([
                name, method_name, root, iterations,
                final_step, residual, status
            ])

            for iteration, step in enumerate(steps, start=2):
                steps_writer.writerow([
                    name, method_name, iteration, step
                ])

            print(name, method_name, root, iterations, status)

print("\nResults saved to results.csv")
print("Step history saved to steps.csv")
