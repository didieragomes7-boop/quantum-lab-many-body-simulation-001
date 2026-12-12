import numpy as np
import json
from qiskit.quantum_info import SparsePauliOp

N = 4
J = 1.0
h = 0.5
times = np.linspace(0, 10, 101)

def op(terms):
    return SparsePauliOp.from_sparse_list(
        terms, num_qubits=N
    ).to_matrix()

H = op([
    ("ZZ", [i, i+1], -J)
    for i in range(N-1)
] + [
    ("X", [i], -h)
    for i in range(N)
])

Mx = op([("X", [i], 1/N) for i in range(N)])
Mz = op([("Z", [i], 1/N) for i in range(N)])
Czz = op([
    ("ZZ", [i, i+1], 1/(N-1))
    for i in range(N-1)
])

psi0 = np.zeros(2**N, dtype=complex)
psi0[0] = 1

energies, vectors = np.linalg.eigh(H)
coefficients = vectors.conj().T @ psi0

def expectation(psi, A):
    return float(np.vdot(psi, A @ psi).real)

def entropy(psi):
    matrix = psi.reshape(4, 4)
    singular = np.linalg.svd(
        matrix, compute_uv=False
    )
    probabilities = singular**2
    probabilities = probabilities[
        probabilities > 1e-14
    ]
    return float(-np.sum(
        probabilities * np.log2(probabilities)
    ))

E_initial = expectation(psi0, H)
results = []

for t in times:
    psi = vectors @ (
        np.exp(-1j * energies * t) * coefficients
    )

    mx = expectation(psi, Mx)
    mz = expectation(psi, Mz)
    czz = expectation(psi, Czz)
    energy = expectation(psi, H)
    entanglement = entropy(psi)

    assert np.isclose(np.linalg.norm(psi), 1)
    assert np.isclose(energy, E_initial)
    assert -1e-10 <= entanglement <= 2+1e-10

    results.append({
        "t": float(t),
        "magnetization_x": mx,
        "magnetization_z": mz,
        "correlation_zz": czz,
        "energy": energy,
        "entanglement_entropy": entanglement
    })

    if round(t*10) % 10 == 0:
        print(
            f"t={t:.1f} | Mx={mx:.6f} | "
            f"Mz={mz:.6f} | Czz={czz:.6f} | "
            f"E={energy:.6f} | S={entanglement:.6f}"
        )

assert np.isclose(
    results[0]["entanglement_entropy"], 0
)
assert np.isclose(
    results[0]["magnetization_z"], 1
)

with open("results/dynamics_004.json", "w") as f:
    json.dump(results, f, indent=4)

peak = max(
    results,
    key=lambda r: r["entanglement_entropy"]
)

print("\nENTANGLEMENT MAXIMUM OBSERVED")
print(f"S = {peak['entanglement_entropy']:.8f}")
print(f"t = {peak['t']:.2f}")

print("\nVALIDATION SCIENTIFIQUE PASS")
print("EXPERIENCE 004 TERMINEE")
