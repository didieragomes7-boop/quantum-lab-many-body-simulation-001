import numpy as np
import json
import time
from qiskit import QuantumCircuit
from qiskit.quantum_info import SparsePauliOp
from qiskit_aer import AerSimulator

N = 4
J = 1.0
h = 0.5
T = 6.5
steps = [1, 2, 5, 10, 20, 50, 100]

terms = [
    ("ZZ", [i, i+1], -J)
    for i in range(N-1)
] + [
    ("X", [i], -h)
    for i in range(N)
]

H = SparsePauliOp.from_sparse_list(
    terms, num_qubits=N
).to_matrix()

energies, vectors = np.linalg.eigh(H)

psi0 = np.zeros(2**N, dtype=complex)
psi0[0] = 1

reference = vectors @ (
    np.exp(-1j * energies * T)
    * (vectors.conj().T @ psi0)
)

def build_circuit(n):
    qc = QuantumCircuit(N)
    dt = T / n

    for _ in range(n):
        for i in range(N-1):
            qc.rzz(-2 * J * dt, i, i+1)

        for i in range(N):
            qc.rx(-2 * h * dt, i)

    qc.save_statevector()
    return qc

def fidelity(a, b):
    return float(abs(np.vdot(a, b))**2)

cpu = AerSimulator(
    method="statevector",
    device="CPU",
    precision="double",
    fusion_enable=False
)

gpu = AerSimulator(
    method="statevector",
    device="GPU",
    precision="double",
    fusion_enable=False
)

def simulate(simulator, circuit):
    durations = []

    simulator.run(circuit).result()

    for _ in range(3):
        start = time.perf_counter()
        result = simulator.run(circuit).result()
        durations.append(
            time.perf_counter() - start
        )

        assert result.success

    state = np.asarray(
        result.get_statevector()
    )

    return state, float(np.median(durations))

results = []

for n in steps:
    qc = build_circuit(n)

    state_cpu, time_cpu = simulate(cpu, qc)
    state_gpu, time_gpu = simulate(gpu, qc)

    f_cpu = fidelity(reference, state_cpu)
    f_gpu = fidelity(reference, state_gpu)
    agreement = fidelity(state_cpu, state_gpu)

    assert np.isclose(
        np.linalg.norm(state_cpu), 1
    )
    assert np.isclose(
        np.linalg.norm(state_gpu), 1
    )
    assert np.isclose(
        agreement, 1, atol=1e-8, rtol=0
    )

    results.append({
        "steps": n,
        "gate_count": 7*n,
        "fidelity_cpu": f_cpu,
        "fidelity_gpu": f_gpu,
        "cpu_gpu_agreement": agreement,
        "cpu_seconds": time_cpu,
        "gpu_seconds": time_gpu
    })

    print(
        f"Steps={n:3d} | "
        f"Gates={7*n:3d} | "
        f"Fidelity CPU={f_cpu:.8f} | "
        f"Fidelity GPU={f_gpu:.8f} | "
        f"CPU={time_cpu:.6f}s | "
        f"GPU={time_gpu:.6f}s"
    )

assert results[-1]["fidelity_cpu"] > 0.99

with open("results/trotter_005.json", "w") as f:
    json.dump({
        "N": N,
        "J": J,
        "h": h,
        "time": T,
        "results": results
    }, f, indent=4)

print("\nVALIDATION SCIENTIFIQUE PASS")
print("EXPERIENCE 005 TERMINEE")
