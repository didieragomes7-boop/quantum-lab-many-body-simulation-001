import numpy as np
import json
from qiskit.quantum_info import SparsePauliOp

N = 4
J = 1.0
h = 0.5

def build_hamiltonian(n, j, h):
    terms = [
        ("ZZ", [i, i + 1], -j)
        for i in range(n - 1)
    ]
    terms += [
        ("X", [i], -h)
        for i in range(n)
    ]
    return SparsePauliOp.from_sparse_list(
        terms, num_qubits=n
    )

operator = build_hamiltonian(N, J, h)
H = operator.to_matrix()
energies, states = np.linalg.eigh(H)

E0 = float(energies[0])
E1 = float(energies[1])
gap = E1 - E0

tests = {
    "hermiticity": bool(
        np.allclose(H, H.conj().T)
    ),
    "eigenvalue_equation": bool(
        np.allclose(H @ states, states * energies)
    ),
    "zero_field": bool(
        np.isclose(np.linalg.eigvalsh(
            build_hamiltonian(N, J, 0).to_matrix()
        )[0], -J * (N - 1))
    ),
    "zero_coupling": bool(
        np.isclose(np.linalg.eigvalsh(
            build_hamiltonian(N, 0, h).to_matrix()
        )[0], -N * h)
    )
}

print("MANY-BODY SIMULATION 001")
print("Spins:", N)
print("Couplage J:", J)
print("Champ h:", h)
print("Dimension:", H.shape)
print("\nHamiltonien:")
print(operator)

print("\nSpectre energetique:")
for i, energy in enumerate(energies):
    print(f"E{i:02d} = {energy:.8f}")

print(f"\nEnergie fondamentale: {E0:.8f}")
print(f"Premier etat excite: {E1:.8f}")
print(f"Gap energetique: {gap:.8f}")

print("\nVALIDATION")
for name, passed in tests.items():
    print(name, "PASS" if passed else "FAIL")

with open("results/hamiltonian_001.json", "w") as f:
    json.dump({
        "N": N,
        "J": J,
        "h": h,
        "eigenvalues": energies.tolist(),
        "ground_energy": E0,
        "first_excited_energy": E1,
        "energy_gap": gap,
        "tests": tests
    }, f, indent=4)

assert all(tests.values()), "Validation failed"
print("\nEXPERIENCE TERMINEE")
