import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.linalg import expm

Path("figures").mkdir(exist_ok=True)

def load(name):
    with open("results/" + name) as f:
        return json.load(f)

prep = load("qpu_006_preparation.json")
counts = load("qpu_006_counts.json")
job = load("qpu_006_job.json")

N = 4
J = 1.0
h = 0.5
T = 1.0
steps = [2, 5, 10]
names = ["Mx", "Mz", "Czz"]

X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])
I = np.eye(2)

def operator(terms):
    result = np.array([[1.0]])
    for i in range(N):
        result = np.kron(
            result, terms.get(i, I)
        )
    return result

Mx = sum(
    operator({i: X}) for i in range(N)
) / N

Mz = sum(
    operator({i: Z}) for i in range(N)
) / N

Czz = sum(
    operator({i: Z, i+1: Z})
    for i in range(N-1)
) / (N-1)

Hx = -h*N*Mx
Hzz = -J*(N-1)*Czz

psi0 = np.zeros(2**N)
psi0[0] = 1

exact_state = expm(
    -1j*(Hx+Hzz)*T
) @ psi0

def observables(state):
    return np.array([
        np.vdot(state, A @ state).real
        for A in [Mx, Mz, Czz]
    ])

exact = observables(exact_state)

assert np.allclose(
    exact,
    [prep["exact"][k] for k in names]
)

def statistics(distribution, function):
    values = []
    weights = []

    for bits, count in distribution.items():
        spins = np.array([
            1-2*int(b) for b in bits
        ])
        values.append(function(spins))
        weights.append(count)

    values = np.array(values)
    weights = np.array(weights)
    shots = int(weights.sum())

    assert shots == 1024

    mean = np.average(
        values, weights=weights
    )

    variance = np.sum(
        weights*(values-mean)**2
    ) / (shots-1)

    se = np.sqrt(variance/shots)

    return float(mean), float(se)

def magnetization(s):
    return np.mean(s)

def correlation(s):
    return np.mean(s[:-1]*s[1:])

def energy_z(s):
    return -J*np.sum(s[:-1]*s[1:])

assert len(counts) == 6

results = []

for i, n in enumerate(steps):
    cx = counts[2*i]
    cz = counts[2*i+1]

    mx, sx = statistics(cx, magnetization)
    mz, sz = statistics(cz, magnetization)
    corr, sc = statistics(cz, correlation)

    measured = np.array([mx, mz, corr])
    errors = np.array([sx, sz, sc])

    dt = T/n
    U = (
        expm(-1j*Hx*dt)
        @ expm(-1j*Hzz*dt)
    )

    state = np.linalg.matrix_power(
        U, n
    ) @ psi0

    ideal = observables(state)

    assert np.allclose(
        ideal,
        [prep["ideal"][str(n)]
         ["observables"][k] for k in names]
    )

    fidelity = float(
        abs(np.vdot(exact_state, state))**2
    )

    energy = -h*N*mx-J*(N-1)*corr

    energy_se = np.sqrt(
        (h*N*sx)**2
        + (J*(N-1)*sc)**2
    )

    mae = float(
        np.mean(abs(measured-exact))
    )

    results.append({
        "steps": n,
        "ideal_fidelity": fidelity,
        "ideal": ideal.tolist(),
        "measured": measured.tolist(),
        "standard_errors": errors.tolist(),
        "energy": float(energy),
        "energy_standard_error": float(energy_se),
        "mae_exact": mae,
        "mae_ideal": float(
            np.mean(abs(measured-ideal))
        )
    })

    print(f"\nSTEPS = {n}")

    for k, v, se in zip(
        names, measured, errors
    ):
        print(f"{k} = {v:.6f} +/- {se:.6f}")

    print(
        f"Energy = {energy:.6f}"
        f" +/- {energy_se:.6f}"
    )
    print(f"MAE = {mae:.6f}")

best = min(
    results, key=lambda r: r["mae_exact"]
)

with open("results/analysis_007.json", "w") as f:
    json.dump({
        "job": job,
        "exact": exact.tolist(),
        "observable_order": names,
        "results": results,
        "best_steps": best["steps"]
    }, f, indent=4)

# Figure 1: observables

x = np.arange(3)
width = 0.2

fig, ax = plt.subplots(figsize=(9, 5))

ax.bar(
    x-1.5*width, exact, width,
    label="Exact"
)

for i, r in enumerate(results):
    ax.bar(
        x+(i-0.5)*width,
        r["measured"], width,
        yerr=r["standard_errors"],
        capsize=3,
        label=f"QPU {r['steps']} steps"
    )

ax.set_xticks(x, names)
ax.set_ylabel("Expectation value")
ax.set_title("Exact vs IBM Quantum measurements")
ax.legend()
fig.tight_layout()
fig.savefig(
    "figures/qpu_observables.png", dpi=300
)
plt.close(fig)

# Figure 2: hardware error

fig, ax = plt.subplots(figsize=(8, 5))

ax.bar(
    [str(n) for n in steps],
    [r["mae_exact"] for r in results]
)

ax.set_xlabel("Trotter steps")
ax.set_ylabel("Mean absolute error")
ax.set_title("QPU accuracy vs circuit complexity")
fig.tight_layout()
fig.savefig(
    "figures/qpu_error.png", dpi=300
)
plt.close(fig)

# Figure 3: entanglement dynamics

dynamics = load("dynamics_004.json")

fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(
    [r["t"] for r in dynamics],
    [r["entanglement_entropy"]
     for r in dynamics]
)

ax.set_xlabel("Time")
ax.set_ylabel("Entanglement entropy (bits)")
ax.set_title("Exact bipartite entanglement dynamics")
ax.grid(alpha=0.25)
fig.tight_layout()
fig.savefig(
    "figures/entanglement_dynamics.png", dpi=300
)
plt.close(fig)

print("\nBEST TRO TTER STEPS:", best["steps"])
print("3 FIGURES GENERATED")
print("VALIDATION SCIENTIFIQUE PASS")
print("EXPERIENCE 007 TERMINEE")
