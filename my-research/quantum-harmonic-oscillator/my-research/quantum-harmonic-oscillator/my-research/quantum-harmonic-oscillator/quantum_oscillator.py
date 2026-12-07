import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from qutip import basis, destroy, coherent, sesolve

# ============================================================
# QUANTUM HARMONIC OSCILLATOR
# Numerical investigation of coherent-state dynamics
#
# Natural units: hbar = omega = m = 1
# ============================================================

N = 40
alpha = 2.0 + 0.0j
omega = 1.0

# Time evolution: ten complete oscillator periods
period = 2 * np.pi / omega
times = np.linspace(0, 10 * period, 1500)

# Creation and annihilation operators
a = destroy(N)
adag = a.dag()

# Dimensionless position and momentum operators
x_operator = (a + adag) / np.sqrt(2)
p_operator = -1j * (a - adag) / np.sqrt(2)

# Number operator and Hamiltonian
number_operator = adag * a
hamiltonian = omega * (number_operator + 0.5 * basis(N, 0) * basis(N, 0).dag())

# Initial coherent state
initial_state = coherent(N, alpha)

# Numerical Schrödinger evolution
result = sesolve(
    hamiltonian,
    initial_state,
    times,
    e_ops=[
        x_operator,
        p_operator,
        hamiltonian,
        number_operator
    ],
    options={"store_states": True}
)

# Numerical expectation values
x_numerical = np.real(result.expect[0])
p_numerical = np.real(result.expect[1])
energy = np.real(result.expect[2])
mean_number = np.real(result.expect[3])

# Analytical coherent-state evolution
alpha_t = alpha * np.exp(-1j * omega * times)

x_analytical = np.sqrt(2) * np.real(alpha_t)
p_analytical = np.sqrt(2) * np.imag(alpha_t)

# Analytical energy and mean occupation number
energy_analytical = omega * (abs(alpha)**2 + 0.5)
number_analytical = abs(alpha)**2

# ============================================================
# PROBABILITY DISTRIBUTION
# ============================================================

probabilities = np.array([
    np.abs(state.full().flatten())**2
    for state in result.states
])

initial_probabilities = probabilities[0]
final_probabilities = probabilities[-1]

occupation_data = pd.DataFrame({
    "occupation_number": np.arange(N),
    "initial_probability": initial_probabilities,
    "final_probability": final_probabilities
})

occupation_data.to_csv(
    "occupation_probabilities.csv",
    index=False
)

# ============================================================
# SAVE TIME SERIES
# ============================================================

data = pd.DataFrame({
    "time": times,
    "x_numerical": x_numerical,
    "x_analytical": x_analytical,
    "p_numerical": p_numerical,
    "p_analytical": p_analytical,
    "energy": energy,
    "mean_occupation": mean_number
})

data.to_csv("quantum_dynamics.csv", index=False)

# ============================================================
# FIGURE 1: POSITION AND MOMENTUM EXPECTATION VALUES
# ============================================================

fig, axes = plt.subplots(2, 1, figsize=(10, 8))

axes[0].plot(times, x_numerical, label="Numerical")
axes[0].plot(
    times, x_analytical, "--",
    label="Analytical"
)
axes[0].set_ylabel("Expectation value of position")
axes[0].set_title("Quantum Position Evolution")
axes[0].legend()
axes[0].grid(alpha=0.3)

axes[1].plot(times, p_numerical, label="Numerical")
axes[1].plot(
    times, p_analytical, "--",
    label="Analytical"
)
axes[1].set_xlabel("Time")
axes[1].set_ylabel("Expectation value of momentum")
axes[1].set_title("Quantum Momentum Evolution")
axes[1].legend()
axes[1].grid(alpha=0.3)

plt.tight_layout()
plt.savefig("quantum_expectation_values.png", dpi=300)
plt.close()

# ============================================================
# FIGURE 2: ENERGY CONSERVATION
# ============================================================

relative_energy_error = np.abs(
    (energy - energy_analytical) / energy_analytical
)

plt.figure(figsize=(10, 5))
plt.plot(times, energy, label="Numerical energy")
plt.axhline(
    energy_analytical,
    linestyle="--",
    label="Analytical energy"
)
plt.xlabel("Time")
plt.ylabel("Energy")
plt.title("Energy Conservation in an Isolated Quantum System")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("energy_conservation.png", dpi=300)
plt.close()

# ============================================================
# FIGURE 3: PHASE-SPACE TRAJECTORY
# ============================================================

plt.figure(figsize=(7, 7))
plt.plot(x_numerical, p_numerical)
plt.xlabel("Position expectation value")
plt.ylabel("Momentum expectation value")
plt.title("Quantum Coherent-State Phase-Space Trajectory")
plt.axis("equal")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("phase_space_trajectory.png", dpi=300)
plt.close()

# ============================================================
# FIGURE 4: OCCUPATION PROBABILITIES
# ============================================================

plt.figure(figsize=(9, 5))

levels = np.arange(N)

plt.plot(
    levels,
    initial_probabilities,
    "o-",
    label="Initial state"
)

plt.plot(
    levels,
    final_probabilities,
    "x--",
    label="Final state"
)

plt.xlabel("Quantum occupation number")
plt.ylabel("Probability")
plt.title("Initial and Final Fock-State Probabilities")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("occupation_probabilities.png", dpi=300)
plt.close()

# ============================================================
# QUANTITATIVE ERROR ANALYSIS
# ============================================================

maximum_position_error = np.max(
    np.abs(x_numerical - x_analytical)
)

maximum_momentum_error = np.max(
    np.abs(p_numerical - p_analytical)
)

maximum_energy_error = np.max(relative_energy_error)

maximum_number_error = np.max(
    np.abs(mean_number - number_analytical)
)

maximum_probability_difference = np.max(
    np.abs(initial_probabilities - final_probabilities)
)

summary = pd.DataFrame({
    "quantity": [
        "Maximum absolute position error",
        "Maximum absolute momentum error",
        "Maximum relative energy error",
        "Maximum mean occupation number error",
        "Maximum occupation probability difference"
    ],
    "value": [
        maximum_position_error,
        maximum_momentum_error,
        maximum_energy_error,
        maximum_number_error,
        maximum_probability_difference
    ]
})

summary.to_csv("numerical_error_summary.csv", index=False)

print("Quantum harmonic oscillator simulation completed.")
print(summary.to_string(index=False))
