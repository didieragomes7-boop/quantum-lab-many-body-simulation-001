# Quantum Lab — Many-Body Simulation 001

**Author:** Didier Alves Gomes  
**Date:** December 2026  
**Project:** Computational Physics and Quantum Computing

## Overview

An independent, AI-assisted scientific computing project
investigating the transverse-field Ising model through
exact diagonalization, quantum circuit simulation,
GPU acceleration and real quantum hardware execution.

## Physical model

Four interacting spin-1/2 particles with open boundaries.

H = -J sum(Z_i Z_{i+1}) - h sum(X_i)

Parameters:

- Number of spins: 4
- Coupling J: 1.0
- Reference transverse field h: 0.5
- Hilbert space dimension: 16
- Reduced Planck constant: 1 (normalized units)

## Experimental workflow

| Experiment | Description | Status |
|---|---|---|
| EXP 001 | Hamiltonian and energy spectrum | Completed |
| EXP 002 | Transverse-field parameter sweep | Completed |
| EXP 003 | Magnetization and spin correlations | Completed |
| EXP 004 | Time evolution and entanglement entropy | Completed |
| EXP 005 | CPU/GPU Trotter simulation | Completed |
| EXP 006 | IBM Quantum hardware execution | Completed |
| EXP 007 | Statistical analysis and visualization | Completed |

## Main results

- Ground-state energy: -3.42703409
- Energy gap: 0.09478759
- Field configurations investigated: 61
- Time samples: 101
- Maximum sampled entanglement entropy: 0.85272273 bits
- Maximum ideal Trotter fidelity: 99.853331%

## Quantum hardware

- Backend: ibm_marrakesh
- Logical qubits: 4
- Quantum circuits: 6
- Shots per circuit: 1024
- Total shots: 6144
- Job ID: dcekpi7amn1s73arp3tg

## Hardware results

| Trotter steps | Ideal fidelity | QPU mean absolute error |
|---|---:|---:|
| 2 | 86.939287% | 0.077917 |
| 5 | 98.147713% | 0.048512 |
| 10 | 99.551206% | 0.077646 |

Five Trotter steps produced the lowest observed mean
absolute error across the three measured observables.

This result illustrates the trade-off between mathematical
approximation accuracy and quantum hardware errors.

## Scientific figures

### Quantum hardware observables

![QPU observables](figures/qpu_observables.png)

### Circuit complexity and accuracy

![QPU error](figures/qpu_error.png)

### Exact entanglement dynamics

![Entanglement](figures/entanglement_dynamics.png)

## Technology stack

- Python
- NumPy
- SciPy
- Matplotlib
- Qiskit
- Qiskit Aer
- IBM Quantum Runtime
- NVIDIA RTX 3060 Ti
- CUDA
- Ubuntu

## Reproduce the hardware data analysis

From the repository root, with dependencies installed:

    python src/analysis_007.py

Archived measurement counts are provided in results/.
No IBM Quantum account is required for this analysis.

## Limitations

- Four-spin finite-size model.
- No thermodynamic phase transition demonstrated.
- No quantum computational advantage claimed.
- Hardware results are based on one measurement campaign.
- Statistical errors exclude systematic hardware errors.
- Full hardware-state fidelity was not measured.
- Entanglement entropy was calculated from exact simulation,
  not measured on the quantum processor.
- Independent clean-environment reproduction remains pending.

## Development methodology

This independent educational project was developed with
AI assistance from ChatGPT for mathematical explanations,
software implementation, debugging and scientific analysis.

The author executed the experiments, examined the outputs
and participated in the experimental workflow.

This project is a technical portfolio contribution,
not a peer-reviewed research publication.

## Language

French documentation: [README_FR.md](README_FR.md)
