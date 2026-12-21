import math
import cmath

TOL = 1e-9
MAX_ITER = 200


def valid(x):
    if isinstance(x, complex):
        return math.isfinite(x.real) and math.isfinite(x.imag) and abs(x) <= 1e12
    return math.isfinite(x) and abs(x) <= 1e12


def finish(x, i, step, f, status, steps):
    residual = abs(f(x)) if x is not None else None
    return x, i, step, residual, status, steps


def bisection(f, a, b):
    steps = []
    previous = None

    if f(a) == 0:
        return finish(a, 0, "-", f, "converged", steps)
    if f(b) == 0:
        return finish(b, 0, "-", f, "converged", steps)
    if f(a) * f(b) > 0:
        return finish(None, 0, "-", f, "no_bracket", steps)

    for i in range(1, MAX_ITER + 1):
        x = (a + b) / 2

        if not valid(x) or not valid(f(x)):
            return finish(x, i, "-", f, "diverged", steps)

        step = "-" if previous is None else abs(x - previous)

        if previous is not None:
            steps.append((i, step))

        if f(x) == 0 or (previous is not None and step < TOL):
            return finish(x, i, step, f, "converged", steps)

        if f(a) * f(x) < 0:
            b = x
        else:
            a = x

        previous = x

    return finish(x, MAX_ITER, step, f, "max_iter", steps)


def false_position(f, a, b):
    steps = []
    previous = None

    if f(a) == 0:
        return finish(a, 0, "-", f, "converged", steps)
    if f(b) == 0:
        return finish(b, 0, "-", f, "converged", steps)
    if f(a) * f(b) > 0:
        return finish(None, 0, "-", f, "no_bracket", steps)

    for i in range(1, MAX_ITER + 1):
        fa = f(a)
        fb = f(b)

        if fb - fa == 0:
            return finish(None, i - 1, "-", f, "failed", steps)

        x = b - fb * (b - a) / (fb - fa)

        if not valid(x) or not valid(f(x)):
            return finish(x, i, "-", f, "diverged", steps)

        step = "-" if previous is None else abs(x - previous)

        if previous is not None:
            steps.append((i, step))

        if f(x) == 0 or (previous is not None and step < TOL):
            return finish(x, i, step, f, "converged", steps)

        if fa * f(x) < 0:
            b = x
        else:
            a = x

        previous = x

    return finish(x, MAX_ITER, step, f, "max_iter", steps)


def fixed_point(g, f, x0):
    steps = []
    x = x0

    for i in range(1, MAX_ITER + 1):
        try:
            xn = g(x)
        except (ValueError, OverflowError, ZeroDivisionError):
            return finish(x, i, "-", f, "failed", steps)

        if not valid(xn):
            return finish(xn, i, "-", f, "diverged", steps)

        step = abs(xn - x)
        steps.append((i, step))

        if step < TOL or f(xn) == 0:
            return finish(xn, i, step, f, "converged", steps)

        x = xn

    return finish(x, MAX_ITER, step, f, "max_iter", steps)


def newton(f, df, x0):
    steps = []
    x = x0

    for i in range(1, MAX_ITER + 1):
        try:
            derivative = df(x)

            if derivative == 0:
                return finish(x, i - 1, "-", f, "failed", steps)

            xn = x - f(x) / derivative

        except (ValueError, OverflowError, ZeroDivisionError):
            return finish(x, i, "-", f, "failed", steps)

        if not valid(xn):
            return finish(xn, i, "-", f, "diverged", steps)

        step = abs(xn - x)
        steps.append((i, step))

        if step < TOL or f(xn) == 0:
            return finish(xn, i, step, f, "converged", steps)

        x = xn

    return finish(x, MAX_ITER, step, f, "max_iter", steps)


def secant(f, x0, x1):
    steps = []

    for i in range(1, MAX_ITER + 1):
        denominator = f(x1) - f(x0)

        if denominator == 0:
            return finish(x1, i - 1, "-", f, "failed", steps)

        try:
            xn = x1 - f(x1) * (x1 - x0) / denominator
        except (ValueError, OverflowError, ZeroDivisionError):
            return finish(x1, i, "-", f, "failed", steps)

        if not valid(xn):
            return finish(xn, i, "-", f, "diverged", steps)

        step = abs(xn - x1)
        steps.append((i, step))

        if step < TOL or f(xn) == 0:
            return finish(xn, i, step, f, "converged", steps)

        x0, x1 = x1, xn

    return finish(x1, MAX_ITER, step, f, "max_iter", steps)


def muller(f, x0, x1, x2):
    steps = []

    for i in range(1, MAX_ITER + 1):
        h1 = x1 - x0
        h2 = x2 - x1

        if h1 == 0 or h2 == 0 or h1 + h2 == 0:
            return finish(x2, i - 1, "-", f, "failed", steps)

        d1 = (f(x1) - f(x0)) / h1
        d2 = (f(x2) - f(x1)) / h2

        a = (d2 - d1) / (h1 + h2)
        b = a * h2 + d2
        c = f(x2)

        discriminant = cmath.sqrt(b * b - 4 * a * c)

        if abs(b + discriminant) >= abs(b - discriminant):
            denominator = b + discriminant
        else:
            denominator = b - discriminant

        if denominator == 0:
            return finish(x2, i - 1, "-", f, "failed", steps)

        dx = -2 * c / denominator
        xn = x2 + dx

        if not valid(xn):
            return finish(xn, i, "-", f, "diverged", steps)

        step = abs(xn - x2)
        steps.append((i, step))

        if step < TOL or abs(f(xn)) == 0:
            return finish(xn, i, step, f, "converged", steps)

        x0, x1, x2 = x1, x2, xn

    return finish(x2, MAX_ITER, step, f, "max_iter", steps)