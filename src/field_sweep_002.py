import numpy as np
import json
from qiskit.quantum_info import SparsePauliOp

N = 4
J = 1.0
fields = np.linspace(0, 3, 61)
results = []

for h in fields:
    terms = [
        ("ZZ", [i, i+1], -J)
        for i in range(N-1)
    ]
    terms += [
        ("X", [i], -h)
        for i in range(N)
    ]

    H = SparsePauliOp.from_sparse_list(
        terms, num_qubits=N
    ).to_matrix()

    energies = np.linalg.eigvalsh(H)

    results.append({
        "h": float(h),
        "ground_energy": float(energies[0]),
        "energy_gap": float(energies[1]-energies[0])
    })

    print(f"h={h:.2f} | E0={energies[0]:.6f} | Gap={energies[1]-energies[0]:.6f}")

with open("results/field_sweep_002.json", "w") as f:
    json.dump(results, f, indent=4)

print("EXPERIENCE 002 TERMINEE")
