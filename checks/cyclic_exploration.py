"""Exploratory search in the archived six-character chart. No proof by residuals."""
from pathlib import Path
import runpy
import numpy as np


def main():
    source = (Path(__file__).resolve().parents[1] / "archive" / "continuation" /
              "exhibits" / "C6-Kubiksystem.py")
    data = runpy.run_path(str(source))

    def embed(pair):
        return pair[0]+pair[1]*np.exp(1j*np.pi/3)

    tensor = np.zeros((80, 56, 56), complex)
    for r, row in enumerate(data["TENSOR"]):
        for (i, j), val in row.items():
            tensor[r, i, j] += embed(val)
            tensor[r, j, i] += embed(val)
    ev = np.array([[embed(a) for a in b] for b in data["EVAL"]])
    flattened = tensor.reshape(-1, 56)
    null = np.linalg.svd(ev, full_matrices=True)[2][6:].conj().T.copy()
    section = ev.conj().T @ np.linalg.inv(ev @ ev.conj().T)
    target = np.array([embed(x) for x in data["FERMAT"]])
    rng = np.random.default_rng(16)
    fermat = np.zeros(56, complex)
    for (name, _), val in zip(data["GROUPS"], (1j, 1, *([2**.5]*4))):
        fermat[data["INDEX"][name][0]] = val/6**.5

    def jac(x):
        return (flattened @ x).reshape(80, 56)

    def norm(x):
        return np.linalg.norm((jac(x) @ x)*0.5-target)

    def minimize(x, steps=130):
        mu = 0.1
        for _ in range(steps):
            a = jac(x)
            residual = (a @ x)*0.5-target
            j = a @ null
            c = j.conj().T
            matrix, rhs = c @ j, c @ residual
            n = np.linalg.norm(residual)
            if n < 1e-10 or np.linalg.norm(rhs) < 1e-10:
                break
            while mu < 1e10:
                delta = -np.linalg.solve(matrix+mu*np.eye(50), rhs)
                y = x+null @ delta
                if norm(y) < n:
                    mu = max(mu*0.3, 1e-13)
                    x = y
                    break
                mu *= 5
            else:
                break
        return float(norm(x)), x

    if norm(fermat) > 1e-12 or np.linalg.norm(ev @ null) > 1e-10:
        raise ArithmeticError("Fermat or nullspace control")
    x = fermat+null @ (rng.normal(size=50)+1j*rng.normal(size=50))*0.05
    control = minimize(x)[0]
    if control > 1e-7:
        raise ArithmeticError("Numerical control failed")
    print("Perturbed Fermat control", control, flush=True)
    target[data["MROW"]] = -10
    for branch, rhs in enumerate(data["branches"]()):
        v = section @ rhs
        best = float("inf")
        for i in range(16):
            y = (rng.normal(size=50)+1j*rng.normal(size=50))*(0.1, 0.3, 1., .04)[i % 4]
            if i % 2:
                y += null.conj().T @ fermat
            error, candidate = minimize(v+null @ y)
            best = min(error, best)
            if error < 1e-7:
                print("Approximation requiring exact reconstruction", candidate.tolist())
        print("Branch", branch, "best residual", best, flush=True)


if __name__ == "__main__":
    main()
