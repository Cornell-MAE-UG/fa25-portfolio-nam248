import math
import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# Unit Conversions (Granta SI -> Assignment US Customary Units)
# =============================================================================
GPA_TO_PSI = 145_037.7377        # 1 GPa -> psi
MPA_TO_PSI = 145.0377377         # 1 MPa -> psi
MPAR_M_TO_PSIR_IN = 910.0477     # 1 MPa*sqrt(m) -> psi*sqrt(in)
KGM3_TO_LBIN3 = 3.6127292e-5     # 1 kg/m^3 -> lb/in^3
USDKG_TO_USDLB = 0.45359237      # 1 $/kg -> $/lb

# =============================================================================
# Assignment Handle Specifications
# =============================================================================
M = 600.0          # Rated torque (in-lbf)
A_CRACK = 0.04     # Assumed crack depth (in) [1 mm]
F_GEOM = 1.12      # Edge-crack geometry factor (matches baseline X_K = 1.06)

REQ_DELTA = 1.0    # Minimum handle deflection at load point (in)
REQ_XO = 2.0       # Static safety factor (yield for ductile, ultimate for brittle)
REQ_XK = 2.0       # Fracture safety factor
REQ_XS = 1.5       # Fatigue safety factor (10^5 cycles, R = -1)


def handle_limits(mat, sf_buffer=1.0):
    """Return governing allowable handle stress (psi) and which mode controls it."""
    limits = {
        "Static Yield": mat["s_static"] / (REQ_XO * sf_buffer),
        "Fatigue":      mat["s_fatigue"] / (REQ_XS * sf_buffer),
        "Fracture":     mat["KIC"] / (REQ_XK * sf_buffer * F_GEOM * math.sqrt(math.pi * A_CRACK)),
    }
    governing_mode = min(limits, key=limits.get)
    return limits[governing_mode], governing_mode, limits


def evaluate_handle(mat, L, b, h):
    """Evaluate handle bending stress, deflection, safety factors, weight, and cost."""
    I = (b * h**3) / 12.0
    delta = (M * L**2) / (3.0 * mat["E"] * I)
    sigma_max = (6.0 * M) / (b * h**2)
    K_applied = F_GEOM * sigma_max * math.sqrt(math.pi * A_CRACK)

    X_o = mat["s_static"] / sigma_max
    X_K = mat["KIC"] / K_applied
    X_S = mat["s_fatigue"] / sigma_max

    weight = mat["rho"] * L * b * h
    cost = weight * mat["cost_per_lb"]

    passed = (
        delta >= REQ_DELTA
        and X_o >= REQ_XO
        and X_K >= REQ_XK
        and X_S >= REQ_XS
    )

    return {
        "L": L, "b": b, "h": h,
        "delta": delta,
        "sigma_max_ksi": sigma_max / 1e3,
        "X_o": X_o,
        "X_K": X_K,
        "X_S": X_S,
        "weight_lb": weight,
        "cost_usd": cost,
        "passed": passed,
    }


def solve_handle_bh(mat, L, target_delta=1.0, sf_buffer=1.0):
    """Exact closed-form (b, h) for a handle of length L hitting target_delta at sigma_allow."""
    sigma_allow, mode, _ = handle_limits(mat, sf_buffer=sf_buffer)
    h = (2.0 * L**2 * sigma_allow) / (3.0 * mat["E"] * target_delta)
    b = (6.0 * M) / (sigma_allow * h**2)
    return b, h, sigma_allow, mode


def print_handle_report(title, res):
    status = "PASS" if res["passed"] else "FAIL"
    print(f"\n{'=' * 64}")
    print(f"{title}  -->  [{status}]")
    print(f"{'=' * 64}")
    print(f"  Handle Dimensions : L = {res['L']:.3f} in, b = {res['b']:.3f} in, h = {res['h']:.3f} in")
    print(f"  Load-Point Defl.  : {res['delta']:.3f} in   (Req >= {REQ_DELTA:.2f}) [{'OK' if res['delta'] >= REQ_DELTA else 'FAIL'}]")
    print(f"  Max Normal Stress : {res['sigma_max_ksi']:.2f} ksi")
    print(f"  Static SF (X_o)   : {res['X_o']:.2f}       (Req >= {REQ_XO:.2f}) [{'OK' if res['X_o'] >= REQ_XO else 'FAIL'}]")
    print(f"  Fracture SF (X_K) : {res['X_K']:.2f}       (Req >= {REQ_XK:.2f}) [{'OK' if res['X_K'] >= REQ_XK else 'FAIL'}]")
    print(f"  Fatigue SF (X_S)  : {res['X_S']:.2f}       (Req >= {REQ_XS:.2f}) [{'OK' if res['X_S'] >= REQ_XS else 'FAIL'}]")
    print(f"  Handle Weight     : {res['weight_lb']:.2f} lb")
    print(f"  Material Cost     : ${res['cost_usd']:.2f}")


def plot_handle_design_space(mat, L, pick_b=None, pick_h=None):
    """Plot the feasible (h, b) handle design region for a fixed length L."""
    sigma_allow, mode, _ = handle_limits(mat, sf_buffer=1.0)
    h_max = (2.0 * L**2 * sigma_allow) / (3.0 * mat["E"] * REQ_DELTA)

    h_vals = np.linspace(0.45 * h_max, 1.15 * h_max, 400)
    b_stress_min = (6.0 * M) / (sigma_allow * h_vals**2)
    b_defl_max = (4.0 * M * L**2) / (mat["E"] * REQ_DELTA * h_vals**3)

    # Extra contour for higher sensitivity (e.g., delta = 1.25 in and 1.50 in)
    b_defl_125 = (4.0 * M * L**2) / (mat["E"] * 1.25 * h_vals**3)
    b_defl_150 = (4.0 * M * L**2) / (mat["E"] * 1.50 * h_vals**3)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(h_vals, b_stress_min, "r-", lw=2, label=f"Stress limit ({mode}: {sigma_allow/1e3:.1f} ksi)")
    ax.plot(h_vals, b_defl_max, "b-", lw=2, label="Deflection limit (δ = 1.00 in)")
    ax.plot(h_vals, b_defl_125, "b--", lw=1.2, alpha=0.7, label="δ = 1.25 in")
    ax.plot(h_vals, b_defl_150, "b:", lw=1.2, alpha=0.7, label="δ = 1.50 in")

    feasible = b_defl_max >= b_stress_min
    ax.fill_between(h_vals, b_stress_min, b_defl_max, where=feasible,
                    color="limegreen", alpha=0.25, label="Feasible handle region")

    if pick_b is not None and pick_h is not None:
        res = evaluate_handle(mat, L, pick_b, pick_h)
        ax.plot(pick_h, pick_b, "ko", ms=8,
                label=f"Chosen (h={pick_h:.3f}\", b={pick_b:.3f}\", δ={res['delta']:.2f}\")")

    ax.set_xlabel("Handle Width h (in)  [bending direction, I = bh³/12]")
    ax.set_ylabel("Handle Thickness b (in)")
    ax.set_title(f"Feasible Handle Design Space: {mat['name']} (L = {L:.1f} in)")
    ax.set_ylim(0, min(2.5, 2.2 * float(np.interp(h_max, h_vals, b_stress_min))))
    ax.grid(True, alpha=0.35)
    ax.legend(loc="upper right", fontsize=9)
    plt.tight_layout()
    plt.show()


# =============================================================================
# 1. Verify Script Against Assignment Baseline (M42 Steel)
# =============================================================================
m42_baseline = {
    "name": "M42 Steel (Baseline)",
    "E": 32.0e6,
    "s_static": 370.0e3,
    "KIC": 15.0e3,
    "s_fatigue": 150.0e3,
    "rho": 0.29,
    "cost_per_lb": 6.0,
}
print_handle_report("Baseline Check: M42 Steel", evaluate_handle(m42_baseline, L=16.0, b=0.50, h=0.45))


# =============================================================================
# 2. ADI 900 Material Properties
#    Replace the numbers below with your exact Granta EduPack datasheet values
#    (conservative bounds: UPPER E and rho; LOWER yield, fatigue, and KIC).
# =============================================================================
adi_900 = {
    "name": "Cast iron, austempered ductile, ADI 900",
    "E": 23.6e6,              # Young's modulus (psi)
    "s_static": 79.8e3,       # Yield strength (psi) - ductile
    "KIC": 90.1e3,      # Fracture toughness (psi*sqrt(in))
    "s_fatigue": 60.2e3 ,      # Fatigue strength (psi)
    "rho": 0.256,        # Density (lb/in^3)
    "cost_per_lb": 0.2,  # Material cost ($/lb)
}

sigma_allow, mode, all_lims = handle_limits(adi_900)
print(f"\nADI 900 Handle Stress Limits (ksi): "
      + ", ".join(f"{k} = {v/1e3:.2f}" for k, v in all_lims.items()))
print(f"Governing Mode: {mode} ({sigma_allow/1e3:.2f} ksi)")


# =============================================================================
# 3. Sweep Handle Length L and Target Deflection to Determine (b, h)
# =============================================================================
TARGET_DELTA = 1.20   # Aim above 1.0 in for better sensitivity and FEM headroom
SF_BUFFER = 1.05      # 5% margin above minimum safety factors

print(f"\n{'=' * 74}")
print(f"Handle Sizing Sweep (Target δ = {TARGET_DELTA:.2f} in, SF Buffer = {(SF_BUFFER-1)*100:.0f}%)")
print(f"{'=' * 74}")
print(f"{'L (in)':>7} | {'h (in)':>7} | {'b (in)':>7} | {'b/h':>6} | {'Weight (lb)':>11} | {'Cost ($)':>9}")
print("-" * 74)

for L_try in np.arange(14.0, 24.5, 1.0):
    b_req, h_req, _, _ = solve_handle_bh(adi_900, L_try, target_delta=TARGET_DELTA, sf_buffer=SF_BUFFER)
    res = evaluate_handle(adi_900, L_try, b_req, h_req)
    print(f"{L_try:7.1f} | {h_req:7.3f} | {b_req:7.3f} | {b_req/h_req:6.2f} | {res['weight_lb']:11.2f} | {res['cost_usd']:9.2f}")


# =============================================================================
# 4. Validate Your Chosen Rounded Handle Dimensions + Plot Design Wedge
# =============================================================================
L_final = 20.0
h_final = 0.4
b_final = 0.6

final_res = evaluate_handle(adi_900, L=L_final, b=b_final, h=h_final)
print_handle_report("Selected Handle Design: ADI 900", final_res)

plot_handle_design_space(adi_900, L=L_final, pick_b=b_final, pick_h=h_final)