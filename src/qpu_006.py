import numpy as np
import json
import sys
from qiskit import QuantumCircuit
from qiskit.quantum_info import (
    SparsePauliOp, Statevector
)
from qiskit.transpiler.preset_passmanagers import (
    generate_preset_pass_manager
)
from qiskit_ibm_runtime import (
    QiskitRuntimeService, SamplerV2
)

N = 4
J = 1.0
h = 0.5
T = 1.0
STEPS = [2, 5, 10]
SHOTS = 1024

def op(terms):
    return SparsePauliOp.from_sparse_list(
        terms, num_qubits=N
    )

Mx = op([("X", [i], 1/N) for i in range(N)])
Mz = op([("Z", [i], 1/N) for i in range(N)])
Czz = op([
    ("ZZ", [i, i+1], 1/(N-1))
    for i in range(N-1)
])

H = (-h*N*Mx - J*(N-1)*Czz).to_matrix()

energies, vectors = np.linalg.eigh(H)
psi0 = np.zeros(2**N, dtype=complex)
psi0[0] = 1

exact = Statevector(
    vectors @ (
        np.exp(-1j*energies*T)
        * (vectors.conj().T @ psi0)
    )
)

def observables(state):
    return {
        "Mx": float(state.expectation_value(Mx).real),
        "Mz": float(state.expectation_value(Mz).real),
        "Czz": float(state.expectation_value(Czz).real)
    }

def circuit(n):
    qc = QuantumCircuit(N)
    dt = T/n

    for _ in range(n):
        for i in range(N-1):
            qc.rzz(-2*J*dt, i, i+1)

        for i in range(N):
            qc.rx(-2*h*dt, i)

    return qc

def measure(qc, basis):
    out = qc.copy()

    if basis == "X":
        out.h(range(N))

    out.measure_all()
    return out

references = {}
circuits = []

print("EXACT REFERENCE:", observables(exact))

for n in STEPS:
    qc = circuit(n)
    ideal = Statevector.from_instruction(qc)

    references[str(n)] = {
        "observables": observables(ideal),
        "fidelity": float(
            abs(np.vdot(exact.data, ideal.data))**2
        )
    }

    circuits.extend([
        measure(qc, "X"),
        measure(qc, "Z")
    ])

    print(
        f"Steps={n} | "
        f"Fidelity={references[str(n)]['fidelity']:.8f}"
    )

with open("results/qpu_006_preparation.json", "w") as f:
    json.dump({
        "exact": observables(exact),
        "ideal": references,
        "shots_per_circuit": SHOTS
    }, f, indent=4)

if "--submit" not in sys.argv:
    print("\nPREPARATION COMPLETE")
    print("No quantum job submitted.")
    sys.exit(0)

service = QiskitRuntimeService(name="quantum-lab")

backend = service.least_busy(
    operational=True,
    simulator=False,
    min_num_qubits=N
)

print("BACKEND:", backend.name)

pm = generate_preset_pass_manager(
    backend=backend,
    optimization_level=3,
    seed_transpiler=42
)

first = pm.run(circuits[0])
layout = first.layout.initial_index_layout(
    filter_ancillas=True
)

pm = generate_preset_pass_manager(
    backend=backend,
    optimization_level=3,
    initial_layout=layout,
    seed_transpiler=42
)

isa_circuits = pm.run(circuits)

for i, qc in enumerate(isa_circuits):
    print(
        f"Circuit {i}: depth={qc.depth()} "
        f"operations={dict(qc.count_ops())}"
    )

answer = input("Submit quantum job? [yes/no]: ")

if answer.strip().lower() != "yes":
    print("Submission cancelled.")
    sys.exit(0)

sampler = SamplerV2(mode=backend)
job = sampler.run(isa_circuits, shots=SHOTS)

print("JOB ID:", job.job_id(), flush=True)

with open("results/qpu_006_job.json", "w") as f:
    json.dump({
        "job_id": job.job_id(),
        "backend": backend.name,
        "steps": STEPS,
        "shots": SHOTS,
        "initial_layout": layout
    }, f, indent=4)

result = job.result()

counts = [
    pub.data.meas.get_counts()
    for pub in result
]

with open("results/qpu_006_counts.json", "w") as f:
    json.dump(counts, f, indent=4)

for n, i in zip(STEPS, range(0, 6, 2)):
    print(f"\nSTEPS={n}")
    print("X:", counts[i])
    print("Z:", counts[i+1])

print("\nEXPERIENCE 006 DATA ACQUIRED")
