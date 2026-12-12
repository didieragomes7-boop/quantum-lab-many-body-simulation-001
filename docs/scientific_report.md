# Scientific Report

## Quantum Lab — Many-Body Simulation 001

Author: Didier Alves Gomes
Date: December 12, 2026
Classification: Independent educational research project

## Abstract

This project investigates the static and dynamical
properties of a four-spin transverse-field Ising model.

Exact diagonalization, numerical time evolution,
quantum circuit simulation and IBM Quantum hardware
measurements are compared.

The main experimental objective is to investigate
the trade-off between Trotter approximation accuracy
and quantum hardware errors.

## 1. Experimental methodology

Seven computational experiments were performed:

1. Hamiltonian construction and exact diagonalization.
2. Transverse-field parameter sweep.
3. Magnetization and correlation analysis.
4. Exact time evolution and entanglement entropy.
5. CPU and GPU quantum circuit simulation.
6. Quantum hardware execution.
7. Statistical analysis and visualization.

## 2. Static properties

The reference system contains four spins with
open boundaries, J = 1 and h = 0.5.

The ground-state energy is -3.42703409.
The energy gap is 0.09478759.

A sweep of 61 transverse-field values from 0 to 3
shows increasing transverse magnetization and
decreasing longitudinal correlations.

These results describe a finite-size crossover.
A thermodynamic phase transition is not demonstrated.

## 3. Quantum dynamics

Exact evolution was calculated at 101 time samples
between t = 0 and t = 10.

The initial state is |0000>.

The energy expectation remains equal to -3
within numerical precision.

The maximum sampled bipartite entanglement entropy
is 0.85272273 bits at t = 6.5.

This is a sampled maximum, not a proven global maximum.

## 4. Classical quantum circuit simulation

First-order Trotter circuits were simulated on CPU
and NVIDIA RTX 3060 Ti GPU at t = 6.5.

| Steps | Ideal fidelity | CPU ms | GPU ms |
|---:|---:|---:|---:|
| 1 | 0.60737107 | 0.516 | 1.883 |
| 2 | 0.61865434 | 0.604 | 1.859 |
| 5 | 0.12266847 | 0.795 | 2.559 |
| 10 | 0.70463547 | 1.403 | 3.781 |
| 20 | 0.94859498 | 2.300 | 4.852 |
| 50 | 0.99365214 | 4.797 | 10.017 |
| 100 | 0.99853331 | 13.033 | 17.856 |

CPU and GPU simulations agree numerically.

The CPU is faster for all tested four-qubit circuits.
Timings are medians of three runs after a warm-up.

Trotter convergence is not monotonic over the
full range of tested step counts.

## 5. Quantum hardware execution

Backend: ibm_marrakesh
Job ID: dcekpi7amn1s73arp3tg
Evolution time: 1.0
Logical qubits: 4
Circuits: 6
Shots per circuit: 1024
Total shots: 6144

| Steps | CZ gates per circuit | Maximum depth |
|---:|---:|---:|
| 2 | 12 | 42 |
| 5 | 30 | 84 |
| 10 | 60 | 164 |

Two measurement bases were used for each configuration.

A common initial qubit layout was requested.
Final layout equivalence and calibration details
were not independently verified.

## 6. Experimental results

Exact reference:

- Mx = 0.440394
- Mz = 0.767129
- Czz = 0.706404
- Energy = -3.000000

| Steps | Mx | Mz | Czz | MAE |
|---:|---:|---:|---:|---:|
| 2 | 0.313965 | 0.737305 | 0.628906 | 0.077917 |
| 5 | 0.381348 | 0.735352 | 0.651693 | 0.048512 |
| 10 | 0.369141 | 0.695313 | 0.616536 | 0.077646 |

For five Trotter steps:

- Mx = 0.381348 +/- 0.014470
- Mz = 0.735352 +/- 0.011551
- Czz = 0.651693 +/- 0.014931
- Energy = -2.717773 +/- 0.053329

Uncertainties represent one statistical standard error.

## 7. Interpretation

Five Trotter steps produce the lowest observed
mean absolute error among the tested configurations.

Increasing circuit depth improves ideal Trotter
fidelity in these three configurations, but does
not necessarily improve hardware accuracy.

The observations support a trade-off between
approximation accuracy and hardware errors.

The ranking is descriptive and based on one campaign.
A universal optimal Trotter step count is not established.

## 8. Validation

Validation includes:

- Hamiltonian Hermiticity.
- Eigenvalue equation verification.
- Zero-field and zero-coupling limits.
- Energy conservation in exact evolution.
- State normalization.
- Entanglement entropy bounds.
- CPU/GPU state agreement.
- Independent matrix-exponential reference calculation.
- Measurement shot-count verification.

## 9. Limitations

- Four-spin finite-size model.
- One quantum hardware measurement campaign.
- No systematic hardware uncertainty estimate.
- No complete hardware-state tomography.
- No hardware entanglement entropy measurement.
- No demonstrated quantum computational advantage.
- Independent clean-environment reproduction pending.

## 10. Conclusion

The project demonstrates an end-to-end workflow
connecting a physical Hamiltonian, mathematical
formalization, classical numerical simulation,
quantum circuits and real quantum hardware measurements.

The results illustrate practical limitations of
digital quantum simulation on noisy hardware.

## 11. Development transparency

This independent project was developed with ChatGPT
assistance for mathematical explanations, programming,
debugging, experimental design and data analysis.

The author executed the experiments and participated
in the interpretation and validation of the results.

This report is a technical portfolio document,
not a peer-reviewed scientific publication.
