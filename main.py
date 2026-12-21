
import csv
import math
import cmath

from methods import (
    bisection,
    false_position,
    fixed_point,
    newton,
    secant,
    muller
)


def exp_value(x):
    if isinstance(x, complex):
        return cmath.exp(-x)
    return math.exp(-x)


def atan_value(x):
    if isinstance(x, complex):
        return cmath.atan(x)
    return math.atan(x)


problems = {
    "P1": {
        "f": lambda x: x**3 - 5*x**2 + 11*x - 15,
        "df": lambda x: 3*x**2 - 10*x + 11,
        "a": 1.5,
        "b": 5,
        "x0": 4.2,
        "g": lambda x: x - (x**3 - 5*x**2 + 11*x - 15) / 8,
        "secant": (1.5, 5),
        "muller": (1.5, 3.25, 5)
    },

    "P2": {
        "f": lambda x: exp_value(x) - 3*x,
        "df": lambda x: -exp_value(x) - 3,
        "a": 0,
        "b": 1,
        "x0": 0.5,
        "g": lambda x: exp_value(x) / 3,
        "secant": (0, 1),
        "muller": (0, 0.5, 1)
    },

    "P3": {
        "f": lambda x: (x - 3)**3,
        "df": lambda x: 3*(x - 3)**2,
        "a": 2,
        "b": 4.5,
        "x0": 4.5,
        "g": lambda x: x - (x - 3)**3,
        "secant": (2, 4.5),
        "muller": (2, 3.25, 4.5)
    },

    "P4": {
        "f": lambda x: atan_value(x - 3),
        "df": lambda x: 1 / (1 + (x - 3)**2),
        "a": -1,
        "b": 9,
        "x0": 5,
        "g": lambda x: x - atan_value(x - 3),
        "secant": (-1, 9),
        "muller": (-1, 4, 9)
    }
}


results = []
step_data = []


for name, p in problems.items():

    f = p["f"]

    methods_to_run = [
        ("Bisection", lambda: bisection(f, p["a"], p["b"])),

        ("False Position", lambda: false_position(f, p["a"], p["b"])),

        ("Fixed-Point", lambda: fixed_point(p["g"], f, p["x0"])),

        ("Newton", lambda: newton(f, p["df"], p["x0"])),

        ("Secant", lambda: secant(f, *p["secant"])),

        ("Muller", lambda: muller(f, *p["muller"]))
    ]

    for method_name, run_method in methods_to_run:

        root, iterations, final_step, residual, status, steps = run_method()

        results.append([
            name,
            method_name,
            root,
            iterations,
            final_step,
            residual,
            status
        ])

        for iteration, step in steps:
            step_data.append([
                name,
                method_name,
                iteration,
                step
            ])

        print(
            f"{name} - {method_name}: "
            f"root={root}, "
            f"iterations={iterations}, "
            f"status={status}"
        )


# Additional P1 Muller run with starting values (4, 5, 6)

p = problems["P1"]

root, iterations, final_step, residual, status, steps = muller(
    p["f"], 4, 5, 6
)

results.append([
    "P1 extra",
    "Muller (4, 5, 6)",
    root,
    iterations,
    final_step,
    residual,
    status
])

for iteration, step in steps:
    step_data.append([
        "P1 extra",
        "Muller (4, 5, 6)",
        iteration,
        step
    ])


# Save results.csv

with open("results.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "problem",
        "method",
        "root",
        "iterations",
        "final_step",
        "residual",
        "status"
    ])

    writer.writerows(results)


# Save steps.csv

with open("steps.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "problem",
        "method",
        "iteration",
        "step"
    ])

    writer.writerows(step_data)


print("\nAll 25 runs completed.")
print("Results saved to results.csv")
print("Step data saved to steps.csv")
