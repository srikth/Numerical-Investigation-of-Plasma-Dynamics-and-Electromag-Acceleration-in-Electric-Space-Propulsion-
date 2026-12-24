# Numerical Investigation of Plasma Dynamics and Electromagnetic Acceleration in Electric Space Propulsion

**Author:** Srikanth

## Overview
Electromagnetic electric propulsion systems—such as **Magnetoplasmadynamic (MPD) thrusters** and **Hall-effect thrusters**—accelerate ionized propellant using crossed electric (\(\mathbf{E}\)) and magnetic (\(\mathbf{B}\)) fields rather than thermal expansion alone. By harnessing the volumetric **Lorentz force** (\(\mathbf{J} \times \mathbf{B}\)), these thrusters achieve high exhaust velocities and specific impulses suitable for deep-space cargo and interplanetary missions.

This repository presents a numerical simulation combining **1D steady-state magnetohydrodynamic (MHD) channel flow** across a **10 cm thruster channel**, **macroscopic performance scaling** across discharge currents from **4 kA to 16 kA**, and **single-particle kinetic trajectory integration** illustrating electron \(\mathbf{E} \times \mathbf{B}\) Hall drift.

---

## Key Simulation Results

### 1. Spatial Channel Profiles (`x = 0 to 10 cm`)
Solving the coupled 1D electromagnetic plasma acceleration equations along the thruster axis reveals:
* **Axial Plasma Velocity (\(v_x\)):** Accelerates monotonically from an inlet injection velocity of **~500 m/s** (\(x = 0\text{ cm}\)) to an exhaust velocity of **~6,800 m/s** at the channel exit (\(x = 10\text{ cm}\)).
* **Self-Induced Magnetic Field (\(B\)):** Decreases smoothly from **~0.063 T** near the upstream breech (\(x = 0\text{ cm}\)) down to **0.00 T** at the exit plane (\(x = 10\text{ cm}\)) as the enclosed discharge current drops to zero.
* **Transverse Current Density (\(J\)):** Exhibits a non-uniform U-shaped distribution—peaking at **~6.85 × 10⁵ A/m²** at the inlet and **~7.45 × 10⁵ A/m²** near the exit plane due to back-EMF (\(v \times B\)) and plasma conductivity gradients, with a minimum of **~4.05 × 10⁵ A/m²** around \(x \approx 4.1\text{ cm}\).

### 2. Discharge Current Scaling (`4 kA – 16 kA`)
Evaluating thruster performance across discharge currents from **4 kA to 16 kA**:
* **Electromagnetic Thrust (\(T\)):** Follows the classic quadratic Maecker scaling law (\(T \propto I^2\)), rising from **~1.0 N** at **4 kA** to **~4.0 N** at **8 kA** and **~16.0 N** at **16 kA**.
* **Propulsive Efficiency (\(\eta\)):** Increases steadily with discharge current as electromagnetic body forces dominate over frozen-flow and electrode losses, climbing from **~11%** at **4 kA** to **~47.5%** at **16 kA**.

### 3. Single-Particle Electron \(\mathbf{E} \times \mathbf{B}\) Drift Kinetics
Integrating the Lorentz equation of motion \(\mathbf{F} = -e(\mathbf{E} + \mathbf{v} \times \mathbf{B})\) for an electron in crossed fields:
* Resolves classic **cycloidal gyromotion**, where the electron undergoes tight Larmor oscillations bounded within **\(x \in [-0.55\text{ mm}, 0.0\text{ mm}]\)** while drifting steadily in the \(-\mathbf{y}\) (\(\mathbf{E} \times \mathbf{B}\)) direction down to **\(y \approx -28.5\text{ mm}\)**.
* Demonstrates the fundamental physical mechanism behind azimuthal Hall currents in cross-field plasma accelerators.

---

## Methodology & Physics Model
1. **1D MHD Channel Solver:** Integrates conservation of mass, momentum (incorporating the \(\mathbf{J} \times \mathbf{B}\) Lorentz force), and generalized Ohm's law (\(\mathbf{J} = \sigma(\mathbf{E} + \mathbf{v} \times \mathbf{B})\)) along a 10 cm thruster channel.
2. **Macroscopic Thruster Scaling:** Computes integrated electromagnetic thrust and thrust efficiency across discharge current sweeps (\(I \in [4, 16]\text{ kA}\)).
3. **Charged-Particle Trajectory Integrator:** Uses numerical integration (e.g., Boris pusher / RK4) to resolve sub-millimeter electron cyclotron motion and macroscopic \(\mathbf{E} \times \mathbf{B}\) guiding-center drift.

---

## Repository Structure
```text
├── src/
│   ├── channel_mhd.py       # 1D spatial profiles for velocity, magnetic field, and current density
│   ├── scaling_laws.py      # Discharge current sweeps (4–16 kA) for thrust and efficiency
│   └── particle_drift.py    # Electron E×B Lorentz trajectory integrator
├── results/
│   └── plasma_dynamics.png  # 6-panel channel profiles, current scaling, and E×B drift plots
├── main.py                  # End-to-end simulation script and figure generator
└── requirements.txt         # Python dependencies (NumPy, SciPy, Matplotlib)
```

python main.py
```
