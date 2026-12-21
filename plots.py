import csv
import matplotlib.pyplot as plt


data = {}

with open("steps.csv", "r", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:

        problem = row["problem"]
        method = row["method"]

        iteration = int(row["iteration"])
        step = float(row["step"])

        if step > 0 and problem in ["P1", "P2", "P3", "P4"]:

            key = (problem, method)

            if key not in data:
                data[key] = {
                    "iterations": [],
                    "steps": []
                }

            data[key]["iterations"].append(iteration)
            data[key]["steps"].append(step)


for problem in ["P1", "P2", "P3", "P4"]:

    plt.figure(figsize=(9, 5))

    methods = [
        "Bisection",
        "False Position",
        "Fixed-Point",
        "Newton",
        "Secant",
        "Muller"
    ]

    for method in methods:

        key = (problem, method)

        if key in data:

            plt.plot(
                data[key]["iterations"],
                data[key]["steps"],
                marker="o",
                markersize=3,
                label=method
            )

    plt.yscale("log")
    plt.xlabel("Iteration")
    plt.ylabel("Step size")
    plt.title(f"{problem}: Step Size vs Iteration")
    plt.grid(True, which="both", linestyle=":")
    plt.legend()
    plt.tight_layout()

    plt.savefig(f"{problem}_plot.png", dpi=300)
    plt.close()


print("All four plots saved successfully!")