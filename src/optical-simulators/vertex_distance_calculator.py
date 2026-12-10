"""
Forward Vertex-Distance Power Compensation CLI & Library
--------------------------------------------------------
Computes exact corneal equivalent vergence (Fc) and forward-shifted helmet
lens power (Fh) when moving an ophthalmic prescription from a standard clinical
spectacle trial-frame plane (default 12.0 mm) to a helmet-mounted carrier
plane (typically 25.0 - 35.0 mm).

Historical Provenance Note:
During rapid Week-4 prototyping at InventX 2026, an initial draft evaluated
1 / (1 - delta_d * Fs) (the backward contact-lens sign convention). Reconciling
against Gullstrand paraxial focal-point matching (f_h = f_s + (d_h - d_s))
established the exact forward-shift sign law implemented below:
    F_h = F_s / (1.0 + ((d_h_mm - d_s_mm) / 1000.0) * F_s)

Usage:
    # Non-interactive CLI table (ideal for CI and quick design checks):
    python src/optical-simulators/vertex_distance_calculator.py --vd 30 --spec-vd 12

    # Interactive prompt loop:
    python src/optical-simulators/vertex_distance_calculator.py
"""
import argparse
import numpy as np

DEFAULT_SPECTACLE_VD_MM = 12.0


def compute_forward_compensation(f_spec_d: float, insert_vd_mm: float, spectacle_vd_mm: float = DEFAULT_SPECTACLE_VD_MM) -> dict:
    """Return corneal vergence Fc, exact helmet power Fh, rounded 0.25 D clinical step, and angular magnification."""
    ds_m = spectacle_vd_mm / 1000.0
    dh_m = insert_vd_mm / 1000.0
    delta_m = dh_m - ds_m

    fc = f_spec_d / (1.0 - ds_m * f_spec_d)
    denom_forward = 1.0 + delta_m * f_spec_d
    if denom_forward <= 0.0:
        fh = float("nan")
        quarter_step = float("nan")
        mag = float("nan")
    else:
        fh = f_spec_d / denom_forward
        quarter_step = round(fh * 4.0) / 4.0
        mag = 1.0 / (1.0 - dh_m * fh)

    return {
        "rx_spec_d": float(f_spec_d),
        "corneal_fc_d": float(fc),
        "helmet_fh_d": float(fh),
        "clinical_quarter_d": float(quarter_step),
        "magnification": float(mag),
    }


def print_table(insert_vd: float, spectacle_vd: float = DEFAULT_SPECTACLE_VD_MM) -> None:
    """Compute and display the forward vertex compensation table across myopic and hyperopic powers."""
    d_mm = insert_vd - spectacle_vd
    powers = [-8.0, -6.0, -5.0, -4.5, -4.0, -3.0, -2.0, -1.0, +2.0, +3.0, +4.0, +5.0]

    print("\n" + "=" * 78)
    print(f"   Clinical Spectacle VD : {spectacle_vd:.1f} mm")
    print(f"   Helmet Carrier VD     : {insert_vd:.1f} mm")
    print(f"   Forward Optical Shift : {d_mm:+.1f} mm ({'away from' if d_mm >= 0 else 'toward'} cornea)")
    print("=" * 78)
    print(f"{'Rx @ Spec (D)':>14} | {'Corneal Fc (D)':>15} | {'Exact Fh (D)':>13} | {'0.25 D Step':>12} | {'Mag (M)':>9}")
    print("-" * 78)
    for sp in powers:
        row = compute_forward_compensation(sp, insert_vd, spectacle_vd)
        if np.isnan(row["helmet_fh_d"]):
            print(f"{sp:+14.2f} | {row['corneal_fc_d']:+15.3f} | {'INVALID':>13} | {'N/A':>12} | {'N/A':>9}")
        else:
            print(
                f"{sp:+14.2f} | {row['corneal_fc_d']:+15.3f} | {row['helmet_fh_d']:+13.2f} | "
                f"{row['clinical_quarter_d']:+12.2f} | {row['magnification']:8.3f}x"
            )
    print("-" * 78)


def main() -> None:
    parser = argparse.ArgumentParser(description="Forward vertex-distance compensation table for helmet-mounted optics.")
    parser.add_argument("--vd", type=float, default=None, help="Target helmet insert vertex distance in mm (10 to 100).")
    parser.add_argument(
        "--spec-vd",
        type=float,
        default=DEFAULT_SPECTACLE_VD_MM,
        help="Reference clinical spectacle vertex distance in mm (default: 12.0).",
    )
    args = parser.parse_args()

    if args.vd is not None:
        if not (10.0 <= args.vd <= 100.0):
            raise SystemExit("Error: --vd must be within the practical ophthalmic range 10..100 mm.")
        print_table(args.vd, args.spec_vd)
        return

    print("Vertex Compensation Tool — Enter helmet carrier vertex distance (mm) or 'q' to quit.")
    while True:
        user_input = input("\nHelmet Carrier VD (mm) [10-100] or q: ").strip()
        if user_input.lower() == "q":
            print("Exiting.")
            break
        try:
            insert = float(user_input)
            if insert < 10.0 or insert > 100.0:
                print("Value out of practical range (10–100 mm). Try again.")
                continue
            print_table(insert, args.spec_vd)
        except ValueError:
            print("Invalid input. Please enter a numeric millimeter value or 'q'.")


if __name__ == "__main__":
    main()
