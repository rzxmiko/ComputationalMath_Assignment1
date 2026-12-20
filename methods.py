import math
def bisection(f, a, b):
    steps = []
    if f(a) == 0:
        return a, 0, "-", 0, "converged", steps
    if f(b) == 0:
        return b, 0, "-", 0, "converged", steps
    if f(a) * f(b) > 0:
        return None, 0, "-", None, "no_bracket", steps

    previous = None

    for i in range(1, 201):
        x = (a + b) / 2
        if not math.isfinite(x) or not math.isfinite(f(x)) or abs(x) > 1e12:
            return None, i, "-", None, "diverged", steps
        residual = abs(f(x))

        if previous is None:
            step = "-"
        else:
            step = abs(x - previous)
            steps.append(step)

        if residual == 0 or (previous is not None and step < 1e-9):
            return x, i, step, residual, "converged", steps

        if f(a) * f(x) < 0:
            b = x
        else:
            a = x

        previous = x

    return x, 200, step, residual, "max_iter", steps


def false_position(f, a, b):
    steps = []

    if f(a) == 0:
        return a, 0, "-", 0, "converged", steps
    if f(b) == 0:
        return b, 0, "-", 0, "converged", steps
    if f(a) * f(b) > 0:
        return None, 0, "-", None, "no_bracket", steps

    previous = None

    for i in range(1, 201):
        fa = f(a)
        fb = f(b)

        if fb - fa == 0:
            return None, i - 1, "-", None, "failed", steps

        x = b - fb * (b - a) / (fb - fa)
        if not math.isfinite(x) or not math.isfinite(f(x)) or abs(x) > 1e12:
            return None, i, "-", None, "diverged", steps
        residual = abs(f(x))

        if previous is None:
            step = "-"
        else:
            step = abs(x - previous)
            steps.append(step)

        if residual == 0 or (previous is not None and step < 1e-9):
            return x, i, step, residual, "converged", steps

        if fa * f(x) < 0:
            b = x
        else:
            a = x

        previous = x

    return x, 200, step, residual, "max_iter", steps
