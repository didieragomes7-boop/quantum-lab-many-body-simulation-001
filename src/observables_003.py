import numpy as np
import json
from qiskit.quantum_info import SparsePauliOp

N = 4
J = 1.0
fields = np.linspace(0, 3, 61)
results = []

def op(terms):
    return SparsePauliOp.from_sparse_list(
        terms, num_qubits=N
    ).to_matrix()

Mx = op([("X", [i], 1/N) for i in range(N)])
Mz = op([("Z", [i], 1/N) for i in range(N)])
Mz2 = Mz @ Mz

Czz = op([
    ("ZZ", [i, i+1], 1/(N-1))
    for i in range(N-1)
])

def expectation(rho, A):
    return float(np.trace(rho @ A).real)

for h in fields:
    H = op([
        ("ZZ", [i, i+1], -J)
        for i in range(N-1)
    ] + [
        ("X", [i], -h)
        for i in range(N)
    ])

    energies, states = np.linalg.eigh(H)

    ground = states[:, np.isclose(
        energies, energies[0],
        atol=1e-10, rtol=0
    )]

    rho = ground @ ground.conj().T
    rho = rho / ground.shape[1]

    mx = expectation(rho, Mx)
    mz2 = expectation(rho, Mz2)
    czz = expectation(rho, Czz)

    assert np.isclose(np.trace(rho), 1)
    assert np.isclose(
        energies[0],
        -J*(N-1)*czz - h*N*mx
    )

    results.append({
        "h": float(h),
        "ground_energy": float(energies[0]),
        "magnetization_x": mx,
        "magnetization_z_squared": mz2,
        "correlation_zz": czz
    })

    print(
        f"h={h:.2f} | Mx={mx:.6f} | "
        f"Mz2={mz2:.6f} | Czz={czz:.6f}"
    )

assert np.isclose(results[0]["magnetization_x"], 0)
assert np.isclose(results[0]["magnetization_z_squared"], 1)
assert np.isclose(results[0]["correlation_zz"], 1)

with open("results/observables_003.json", "w") as f:
    json.dump(results, f, indent=4)

print("VALIDATION SCIENTIFIQUE PASS")
print("EXPERIENCE 003 TERMINEE")
