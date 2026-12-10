"""Headless generator for publication-grade InventX 2026 Team 10 optical plots."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def export_all(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": "#cbd5e1",
        "axes.linewidth": 0.9,
        "figure.facecolor": "#faf7f2",
        "axes.facecolor": "#ffffff",
    })

    # 1. Vertex Distance Power Compensation Curves
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 5.2))
    prescriptions = np.linspace(-10, -1, 10)
    for d_ins_mm, col, style, label in [
        (12, "#64748b", "--", "Standard Spectacles (VD = 12 mm, baseline)"),
        (25, "#0f766e", "-", "Helmet Insert VD = 25 mm (+13 mm shift)"),
        (30, "#1d4ed8", "-", "Helmet Insert VD = 30 mm (+18 mm shift)"),
        (38, "#b45309", "-", "Uncorrected Visor Proxy VD = 38 mm (+26 mm shift)"),
    ]:
        delta = (d_ins_mm - 12.0) / 1000.0
        f_comp = prescriptions / (1.0 + delta * prescriptions)
        diff = np.abs(f_comp - prescriptions)
        ax1.plot(np.abs(prescriptions), f_comp, color=col, linestyle=style, lw=2.2, marker="o", markersize=4.5, label=label)
        ax2.plot(np.abs(prescriptions), diff, color=col, linestyle=style, lw=2.2, marker="o", markersize=4.5, label=label)

    ax1.set_title("Required Helmet Lens Power vs. Nominal Rx\n(Myopic Range -1.0 D to -10.0 D)", fontsize=11, fontweight="bold", color="#0f172a")
    ax1.set_xlabel("Spectacle Prescription Magnitude |F_s| at 12 mm VD (Diopters)", fontsize=9.5, color="#334155")
    ax1.set_ylabel("Compensated Helmet Lens Power F_h (Diopters)", fontsize=9.5, color="#334155")
    ax1.grid(True, linestyle="--", alpha=0.45, color="#cbd5e1")
    ax1.legend(fontsize=8.2, frameon=True, facecolor="#ffffff")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    ax2.axhspan(0, 0.25, color="#ecfdf5", alpha=0.8, label="Within +/- 0.25 D clinical tolerance step")
    ax2.axhline(0.25, color="#0f766e", linestyle=":", lw=1.4)
    ax2.set_title("Optical Prescription Error If Uncompensated\n(Why Judges Flagged Vertex Distance in Week 4)", fontsize=11, fontweight="bold", color="#0f172a")
    ax2.set_xlabel("Spectacle Prescription Magnitude |F_s| at 12 mm VD (Diopters)", fontsize=9.5, color="#334155")
    ax2.set_ylabel("Absolute Diopter Error |F_h - F_s| (Diopters)", fontsize=9.5, color="#334155")
    ax2.grid(True, linestyle="--", alpha=0.45, color="#cbd5e1")
    ax2.legend(fontsize=8.0, frameon=True, facecolor="#ffffff")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.suptitle("Vertex Distance Physics: Effective Power Shift Inside a Helmet Viewport", fontsize=12.6, fontweight="bold", color="#14213d", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    fig.savefig(os.path.join(out_dir, "vertex-distance-power-shift.png"), dpi=180)
    plt.close(fig)

    # 2. Clean Non-Overlapping Paraxial Ray Trace Illustration
    fig, ax = plt.subplots(figsize=(13.0, 5.6))
    vd = 30.0
    visor_d = 40.0

    ax.plot([0, 0], [-14, 14], color="#0f766e", lw=2, linestyle=":", alpha=0.6)
    cornea_theta = np.linspace(-0.75, 0.75, 200)
    ax.plot(7.8 * np.cos(cornea_theta) - 7.8, 7.8 * np.sin(cornea_theta), color="#0284c7", lw=3, label="Cornea (R = 7.8 mm, n = 1.376)")
    eye_theta = np.linspace(-np.pi, np.pi, 300)
    ax.plot(12 + 13 * np.cos(eye_theta), 13 * np.sin(eye_theta), color="#94a3b8", lw=1.4, linestyle="--")
    ret_t = np.linspace(-1.05, 1.05, 200)
    ax.plot(25.5 - 12.0 + 12.0 * np.cos(ret_t), 12.0 * np.sin(ret_t), color="#b45309", lw=3.5, label="Retina Plane (Myopic Axial Length = 25.5 mm)")

    lens_y = np.linspace(-26.5, 26.5, 200)
    lens_x = -vd + 0.002 * (lens_y ** 2)
    ax.plot(lens_x, lens_y, color="#1d4ed8", lw=5, alpha=0.85, label="Helmet Rx Lens Plane (d_h = 30 mm, 53 mm Blank)")

    vis_t = np.linspace(-0.70, 0.70, 200)
    ax.plot(-visor_d + 45 - 45 * np.cos(vis_t), 45 * np.sin(vis_t), color="#64748b", lw=4, alpha=0.45, label="Outer Motorcycle Visor Profile (~40 mm)")

    f_comp_mm = -1000.0 / 5.49
    for y0 in np.linspace(-11, 11, 9):
        ax.plot([-58, -vd], [y0, y0], color="#d97706", lw=1.3, alpha=0.85)
        u1 = -y0 / f_comp_mm
        yc = y0 + u1 * vd
        ax.plot([-vd, 0], [y0, yc], color="#d97706", lw=1.3, alpha=0.85)
        ax.plot([0, 25.5], [yc, 0], color="#0f766e", lw=1.2, alpha=0.8)

    ax.annotate("", xy=(0, -24), xytext=(-vd, -24), arrowprops=dict(arrowstyle="<->", color="#1e293b", lw=1.5))
    ax.text(-vd / 2, -21.2, "Helmet Vertex Distance (e.g. 30 mm)\nvs. Standard 12–15 mm Spectacles", ha="center", va="bottom", fontsize=8.8, color="#1e293b", fontweight="bold")
    ax.annotate(
        "53 mm Lens Blank\n(~110.4° Horiz. FOV)",
        xy=(-29, 26.5),
        xytext=(-51, 31),
        ha="center",
        fontsize=8.8,
        color="#1d4ed8",
        fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=1.3),
    )

    ax.set_xlim(-64, 40)
    ax.set_ylim(-33, 39)
    ax.set_aspect("equal")
    ax.set_xlabel("Optical Axis Coordinate (mm, Cornea Vertex = 0 mm)", fontsize=9.5, color="#334155")
    ax.set_ylabel("Vertical Ray Height (mm)", fontsize=9.5, color="#334155")
    ax.set_title("Gullstrand Paraxial Ray-Transfer Simulation: Helmet-Mounted Lens to Myopic Retina", fontsize=11.5, fontweight="bold", color="#0f172a", pad=12)
    ax.grid(True, linestyle="--", alpha=0.35, color="#cbd5e1")
    ax.legend(loc="upper right", fontsize=8.0, frameon=True, facecolor="#ffffff")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "optical-ray-fov-comparison.png"), dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    default_out = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "docs", "assets", "charts"))
    export_all(default_out)
    print(f"Exported optical charts to {default_out}")
