Numerical Investigation of Coherent-State Dynamics in the Quantum Harmonic Oscillator

Overview

This project investigates the time evolution of coherent states in the one-dimensional quantum harmonic oscillator using numerical methods.

The simulation employs the QuTiP quantum mechanics framework to solve the time-dependent Schrödinger equation and examine the relationship between quantum and classical harmonic motion.

The investigation focuses on expectation values, energy conservation, phase-space dynamics and Fock-state occupation probabilities.

Physical Model

The quantum harmonic oscillator is described by the Hamiltonian

H = ℏω(a†a + 1/2)

where:

* ℏ is the reduced Planck constant.
* ω is the angular frequency.
* a† is the creation operator.
* a is the annihilation operator.

Natural units are adopted:

ℏ = ω = m = 1.

The initial state is a coherent state:

|ψ(0)⟩ = |α⟩

with α = 2.

Research Objectives

1. Investigate the time evolution of a coherent quantum state.
2. Compare numerical and analytical position expectation values.
3. Compare numerical and analytical momentum expectation values.
4. Examine energy conservation in an isolated quantum system.
5. Investigate the stability of Fock-state occupation probabilities.
6. Quantify numerical deviations from analytical predictions.

Numerical Method

The simulation uses the Schrödinger equation:

iℏ ∂|ψ⟩/∂t = H|ψ⟩.

The quantum state is represented in a truncated Fock basis containing 40 energy levels.

Time evolution is calculated using QuTiP’s Schrödinger equation solver.

The numerical results are compared with the analytical coherent-state evolution:

α(t) = α(0)e^(-iωt).

The corresponding analytical expectation values are:

⟨x⟩ = √2 Re[α(t)]

⟨p⟩ = √2 Im[α(t)].

The expected energy is constant:

⟨H⟩ = ℏω(|α|² + 1/2).

Generated Results

The simulation generates:

* quantum_dynamics.csv
* occupation_probabilities.csv
* numerical_error_summary.csv
* quantum_expectation_values.png
* energy_conservation.png
* phase_space_trajectory.png
* occupation_probabilities.png

Interpretation

A coherent state of the ideal harmonic oscillator maintains its coherent-state character during evolution.

Its position and momentum expectation values oscillate sinusoidally, while its mean energy remains constant.

The occupation probabilities in the Fock basis are also expected to remain unchanged because the Hamiltonian is diagonal in that basis.

Numerical deviations from analytical predictions provide a measure of the accuracy of the simulation.

Limitations

The Hilbert space is truncated to a finite number of Fock states. Consequently, the accuracy of the simulation depends partly on whether the selected dimension is sufficiently large to represent the initial state.

The investigation considers an ideal isolated harmonic oscillator without environmental interactions, dissipation or external driving.

Technologies

* Python
* QuTiP 5
* NumPy
* Pandas
* Matplotlib

Reproducibility

The experiment is configured to execute automatically through GitHub Actions.

The generated numerical data and figures are uploaded as workflow artifacts.

Author

Durodola Daniel

Physics Undergraduate | Computational Physics | Scientific Computing
