# Mathematical Model

## 1. Transverse-field Ising Hamiltonian

$$
H=-J\sum_{i=1}^{N-1}Z_iZ_{i+1}
-h\sum_{i=1}^{N}X_i
$$

Parameters:

- N = 4 spins
- J = 1.0
- h = 0.5 for the reference configuration
- Open boundary conditions
- Normalized units with hbar = 1

## 2. Hilbert space

$$
\mathcal{H}=(\mathbb{C}^2)^{\otimes N}
$$

$$
\dim(\mathcal{H})=2^N=16
$$

The Hamiltonian is a Hermitian 16 by 16 matrix.

## 3. Energy spectrum

$$
H|\psi_n\rangle=E_n|\psi_n\rangle
$$

The energy gap is defined as:

$$
\Delta E=E_1-E_0
$$

At h = 0.5:

- Ground-state energy: -3.42703409
- First excited energy: -3.33224650
- Energy gap: 0.09478759

## 4. Physical observables

Transverse magnetization:

$$
M_x=\frac{1}{N}\sum_{i=1}^{N}X_i
$$

Longitudinal magnetization:

$$
M_z=\frac{1}{N}\sum_{i=1}^{N}Z_i
$$

Nearest-neighbor correlation:

$$
C_{zz}=\frac{1}{N-1}
\sum_{i=1}^{N-1}Z_iZ_{i+1}
$$

Expectation value:

$$
\langle A\rangle=\mathrm{Tr}(\rho A)
$$

## 5. Quantum dynamics

Initial state:

$$
|\psi(0)\rangle=|0000\rangle
$$

Time evolution:

$$
|\psi(t)\rangle=e^{-iHt}|\psi(0)\rangle
$$

The exact evolution conserves normalization and
the expectation value of the time-independent Hamiltonian.

## 6. Entanglement entropy

The system is partitioned into two subsystems
containing two spins each.

$$
\rho_A=\mathrm{Tr}_B(|\psi\rangle\langle\psi|)
$$

$$
S_A=-\mathrm{Tr}(\rho_A\log_2\rho_A)
$$

For this pure-state bipartition:

$$
0\leq S_A\leq 2
$$

Entropy is calculated from exact statevector evolution.

## 7. Trotter decomposition

Define:

$$
H=H_{ZZ}+H_X
$$

First-order approximation:

$$
U_r(t)=
\left(
e^{-iH_Xt/r}
e^{-iH_{ZZ}t/r}
\right)^r
$$

The corresponding logical gates are RX and RZZ rotations.

## 8. State fidelity

$$
F=|\langle\psi_{\mathrm{exact}}
|\psi_{\mathrm{Trotter}}\rangle|^2
$$

Fidelity is calculated between ideal pure states.
Full hardware-state fidelity is not measured.

## 9. Hardware accuracy

Mean absolute error across the three observables:

$$
\mathrm{MAE}=
\frac{1}{3}
\sum_{k=1}^{3}
|O_k^{\mathrm{QPU}}-O_k^{\mathrm{exact}}|
$$

Statistical standard error:

$$
\mathrm{SE}=\frac{s}{\sqrt{M}}
$$

Here M is the number of measurement shots
and s is the sample standard deviation.

Standard errors assume independent shots and
exclude systematic hardware errors.
