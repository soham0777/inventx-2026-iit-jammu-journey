"""
Interactive Vertex Distance Compensation Table
-----------------------------------------------
Enter the helmet insert vertex distance (mm) and instantly see
the required lens powers for myopia prescriptions.
Press 'q' to quit.
"""
import numpy as np

SPECTACLE_VD = 15.0   # mm, standard spectacle vertex distance

def print_table(insert_vd, spectacle_vd=SPECTACLE_VD):
    """Compute and display the vertex compensation table."""
    d_m = (insert_vd - spectacle_vd) / 1000.0
    powers = np.arange(-1, -11, -1)   # -1 to -10 D myopia

    denom = 1.0 - d_m * powers
    valid = denom > 0
    compensated = np.full_like(powers, np.nan, dtype=float)
    compensated[valid] = powers[valid] / denom[valid]

    print("\n" + "=" * 52)
    print(f"   Spectacle VD  : {spectacle_vd:.0f} mm")
    print(f"   Insert VD     : {insert_vd:.0f} mm")
    print(f"   Compensation  : {d_m*1000:.0f} mm (lens moved {'away' if d_m>0 else 'towards'} eye)")
    print("=" * 52)
    print(f"{'Original (D)':>15}{'Compensated (D)':>20}")
    print("-" * 35)
    for sp, cp in zip(powers, compensated):
        if np.isnan(cp):
            print(f"{sp:+.1f}               INVALID (denominator ≤ 0)")
        else:
            print(f"{sp:+.1f}               {cp:+.2f}")
    print("-" * 35)

def main():
    print("Vertex Compensation Tool — Enter insert distance or 'q' to quit.")
    while True:
        user_input = input("\nInsert VD (mm) [10-100] or q: ").strip()
        if user_input.lower() == 'q':
            print("Exiting.")
            break
        try:
            insert = float(user_input)
            if insert < 10 or insert > 100:
                print("Value out of practical range (10–100 mm). Try again.")
                continue
            print_table(insert)
        except ValueError:
            print("Invalid input. Please enter a number or 'q'.")

if __name__ == "__main__":
    main()