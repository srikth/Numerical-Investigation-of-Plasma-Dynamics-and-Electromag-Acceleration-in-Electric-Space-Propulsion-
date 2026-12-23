
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

MU0, QE, ME = 4e-7*np.pi, 1.602e-19, 9.109e-31
L, W, H = 0.10, 0.20, 0.02        # channel length, width, electrode gap (m)
SIGMA, U0 = 2000.0, 500.0         # conductivity (S/m), inlet speed (m/s)

def solve_channel(I, mdot):
    B0 = MU0 * I / W
    def rhs(x, y, E):
        u, B = y
        j = SIGMA * (E - u * B)
        return [j * B * W * H / mdot, -MU0 * j]
    def run(E):
        return solve_ivp(rhs, (0, L), [U0, B0], args=(E,), rtol=1e-8,
                         atol=1e-10, dense_output=True)
    E = brentq(lambda E: run(E).y[1, -1], 0, 5e4)
    x = np.linspace(0, L, 300)
    u, B = run(E).sol(x)
    j = SIGMA * (E - u * B)
    V = E * H
    thrust = mdot * (u[-1] - U0)
    eff = 0.5 * mdot * (u[-1]**2 - U0**2) / (V * I)
    return dict(x=x, u=u, B=B, j=j, V=V, T=thrust, eff=eff,
                Isp=u[-1] / 9.81, T_theory=B0**2 * W * H / (2 * MU0))

def boris(E, B, dt, n):
    r, v, out = np.zeros(3), np.zeros(3), []
    k = -QE / ME * dt / 2
    for _ in range(n):
        vm = v + k * E
        t = k * B
        vp = vm + np.cross(vm + np.cross(vm, t), 2 * t / (1 + t @ t))
        v = vp + k * E
        r = r + v * dt
        out.append(r)
    return np.array(out)

if __name__ == "__main__":
    mdot = 1e-3                                   # kg/s
    s = solve_channel(10e3, mdot)
    print(f"I=10 kA: thrust={s['T']:.3f} N (theory {s['T_theory']:.3f}), "
          f"Isp={s['Isp']:.0f} s, V={s['V']:.1f} V (no sheath drop), eff={s['eff']:.1%}")

    E, B = np.array([2e4, 0, 0]), np.array([0, 0, 0.02])
    wc = QE * np.linalg.norm(B) / ME
    n, dt = 2000, 0.05 / wc
    r = boris(E, B, dt, n)
    print(f"Electron drift: {r[-1,1]/(n*dt):.3e} m/s (E/B = {-E[0]/B[2]:.3e})")

    fig, ax = plt.subplots(2, 3, figsize=(14, 7.5))
    for a, key, lab in zip(ax.flat, ["u", "B", "j"],
                           ["Velocity (m/s)", "Magnetic field (T)", "Current density (A/m$^2$)"]):
        a.plot(s["x"]*100, s[key]); a.set(xlabel="x (cm)", title=lab)
    I = np.linspace(4e3, 16e3, 25)
    sweep = [solve_channel(i, mdot) for i in I]
    ax[1, 0].plot(I/1e3, [p["T"] for p in sweep]); ax[1, 0].set(xlabel="Current (kA)", title="Thrust (N)")
    ax[1, 1].plot(I/1e3, [p["eff"]*100 for p in sweep]); ax[1, 1].set(xlabel="Current (kA)", title="Efficiency (%)")
    ax[1, 2].plot(r[:, 0]*1e3, r[:, 1]*1e3); ax[1, 2].set(xlabel="x (mm)", ylabel="y (mm)", title="Electron E×B drift")
    for a in ax.flat:
        a.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig("propulsion_results.png", dpi=140)
