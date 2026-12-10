import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, Button
from matplotlib.patches import Circle

# ============================================================================
# Optical Constants & Paraxial Matrices
# ============================================================================

def refraction_matrix(n1, n2, R, spherical_coeff=0.0):
    """Paraxial refraction at a spherical surface with optional spherical aberration."""
    if np.isinf(R) or R == 0:
        return lambda y: np.array([[1, 0], [0, n1 / n2]])
    P = (n2 - n1) / R
    def mat(y):
        M = np.array([[1, 0],
                      [-P / n2, n1 / n2]], dtype=float)
        if spherical_coeff and y != 0.0:
            M[1, 0] -= spherical_coeff * y**2 / n2
        return M
    return mat

def translation_matrix(d, n=1.0):
    """Free-space propagation."""
    return np.array([[1, d / n],
                     [0, 1]], dtype=float)

def thin_lens_matrix(f, spherical_coeff=0.0):
    """Thin lens with optional spherical aberration."""
    if np.isinf(f) or f == 0:
        return lambda y: np.eye(2)
    def mat(y):
        f_eff = f if (spherical_coeff == 0 or y == 0) else f / (1 + spherical_coeff * y**2)
        return np.array([[1, 0],
                         [-1 / f_eff, 1]], dtype=float)
    return mat

# ============================================================================
# Eye Model - High-Resolution Gullstrand (simplified)
# ============================================================================
class EyeModel:
    def __init__(self, condition='normal', axial_length=None):
        self.n_air = 1.0
        self.R_cornea = 7.8          # mm, anterior surface only (simplified)
        self.n_cornea = 1.376
        self.cornea_thickness = 0.5  # mm (neglected in equivalent power calc)

        self.n_aqueous = 1.336
        self.n_vitreous = 1.336

        self.lens_position = 4.0     # mm behind cornea vertex
        # Reduced from 20.0 D to make the eye emmetropic at 24 mm axial length
        self.lens_power = 8.8        # D

        # Default axial lengths for conditions
        conditions = {'normal': 24.0, 'myopia': 25.5, 'hyperopia': 22.5}
        if axial_length is not None:
            self.axial_length = axial_length
            self.condition = 'custom'
        else:
            self.axial_length = conditions.get(condition, 24.0)
            self.condition = condition

        self.R_retina = -12.0        # mm (curvature, negative for concave)

        # Chromatic indices
        self.n_cornea_red, self.n_cornea_blue = 1.373, 1.379
        self.n_aqueous_red, self.n_aqueous_blue = 1.334, 1.338
        self.n_vitreous_red, self.n_vitreous_blue = 1.334, 1.338
        # Chromatic lens power (maintain offset around new value)
        self.lens_power_red = self.lens_power - 0.3   # 8.5 D
        self.lens_power_blue = self.lens_power + 0.3  # 9.1 D

        # Aberration coefficients
        self.spherical_cornea = 0.0002
        self.spherical_lens = 0.0005

    def set_axial_length(self, val):
        self.axial_length = val
        if abs(val - 24.0) < 0.1:
            self.condition = 'normal'
        elif abs(val - 25.5) < 0.1:
            self.condition = 'myopia'
        elif abs(val - 22.5) < 0.1:
            self.condition = 'hyperopia'
        else:
            self.condition = 'custom'

    def total_paraxial_power(self):
        """
        Returns the equivalent power of the eye (diopters) using the Gullstrand
        formula for two separated thin lenses (cornea + crystalline lens).
        """
        P_cornea = (self.n_cornea - self.n_air) / (self.R_cornea / 1000.0)  # in D
        P_lens = self.lens_power
        d = self.lens_position / 1000.0  # separation in meters
        n = self.n_aqueous
        return P_cornea + P_lens - (d / n) * P_cornea * P_lens

# ============================================================================
# Main Interactive Simulator
# ============================================================================
class OpticalSimulator:
    def __init__(self):
        self.eye = EyeModel('normal')
        
        # Single Lens Setup
        self.lens_distance = 18.0       # mm, vertex distance (positive)
        self.lens_power = -4.0          # D

        self.visor_distance = 28.0      # mm, vertex distance of visor (positive)
        self.lens_diameter = 40.0       # mm

        # Visor parameters
        self.visor_R = 120.0            # mm radius of curvature
        self.visor_thickness = 2.0      # mm
        self.visor_n = 1.49             # typical polycarbonate

        # Flags
        self.include_chromatic = False
        self.include_spherical = False

        # Pupil radius (eye's aperture stop)
        self.pupil_radius = 1.8          # mm

        plt.style.use('dark_background')
        self.fig = plt.figure(figsize=(18, 9))
        gs = self.fig.add_gridspec(1, 2, width_ratios=[3.5, 1])
        self.ax_main = self.fig.add_subplot(gs[0])
        self.ax_info = self.fig.add_subplot(gs[1])
        self.ax_info.axis('off')
        
        # Leave room at bottom for sliders
        plt.subplots_adjust(left=0.05, bottom=0.30, right=0.98, top=0.95, wspace=0.05)

        self._setup_ui()
        self.fig.canvas.mpl_connect('key_press_event', self.on_key)
        self.update(None)

    def _setup_ui(self):
        # Slider Layout
        self.ax_vd   = plt.axes([0.08, 0.20, 0.35, 0.02])
        self.ax_lp   = plt.axes([0.08, 0.14, 0.35, 0.02])
        self.ax_axl  = plt.axes([0.08, 0.08, 0.35, 0.02]) 

        self.ax_vis  = plt.axes([0.55, 0.20, 0.30, 0.02])
        self.ax_diam = plt.axes([0.55, 0.14, 0.30, 0.02])

        # Sliders
        self.slider_vd = Slider(self.ax_vd, 'Rx VD (mm)', 5, 60, valinit=self.lens_distance, valstep=0.5, color='#E040FB')
        self.slider_lp = Slider(self.ax_lp, 'Rx Pwr (D)', -20, 20, valinit=self.lens_power, valstep=0.25, color='#E040FB')
        self.slider_axl = Slider(self.ax_axl, 'Axial Len', 20, 28, valinit=self.eye.axial_length, valstep=0.1, color='#FFD54F')
        
        self.slider_vis = Slider(self.ax_vis, 'Visor Dist', 20, 100, valinit=self.visor_distance, valstep=0.5, color='#80DEEA')
        self.slider_diam = Slider(self.ax_diam, 'Lens Diam', 20, 80, valinit=self.lens_diameter, valstep=1, color='#B0BEC5')

        sliders = [self.slider_vd, self.slider_lp, self.slider_vis, self.slider_diam, self.slider_axl]
        for s in sliders:
            s.on_changed(self.update)

        # Reset button
        self.ax_reset = plt.axes([0.88, 0.08, 0.08, 0.06])
        self.btn_reset = Button(self.ax_reset, 'Reset', color='#333', hovercolor='#555')
        self.btn_reset.on_clicked(self.reset)

    def reset(self, event):
        self.slider_vd.set_val(18.0)
        self.slider_lp.set_val(-4.0)
        self.slider_vis.set_val(28.0)
        self.slider_diam.set_val(40.0)
        self.slider_axl.set_val(24.0)
        self.eye = EyeModel('normal')
        self.include_chromatic = False
        self.include_spherical = False
        self.update(None)

    def on_key(self, event):
        if event.key == 'q':
            plt.close('all')
            return
        elif event.key == '1':
            self.slider_axl.set_val(24.0)
            self.eye = EyeModel('normal')
            self.update(None)
        elif event.key == '2':
            self.slider_axl.set_val(25.5)
            self.eye = EyeModel('myopia')
            self.update(None)
        elif event.key == '3':
            self.slider_axl.set_val(22.5)
            self.eye = EyeModel('hyperopia')
            self.update(None)
        elif event.key == 'c':
            self.include_chromatic = not self.include_chromatic
            self.update(None)
        elif event.key == 'p':
            self.include_spherical = not self.include_spherical
            self.update(None)

    # --------------------------------------------------------------------------
    # Drawing
    # --------------------------------------------------------------------------
    def _smooth_arc(self, cx, cy, R, theta_start, theta_end, points=1000):
        theta = np.linspace(theta_start, theta_end, points)
        return cx + R * np.cos(theta), cy + R * np.sin(theta)

    def draw_eye(self):
        eye = self.eye
        Rc = eye.R_cornea
        theta_max = np.arcsin(6.5 / Rc)
        x_c, y_c = self._smooth_arc(-Rc, 0, Rc, -theta_max, theta_max)
        self.ax_main.plot(x_c, y_c, color='#00E5FF', lw=3)
        x_c_back, y_c_back = self._smooth_arc(-Rc, 0, Rc - eye.cornea_thickness, -theta_max, theta_max)
        self.ax_main.plot(x_c_back, y_c_back, color='#00E5FF', lw=1, alpha=0.5)

        # Iris and pupil
        self.ax_main.add_patch(Circle((0, 0), 3.5, color='#8B4513', alpha=0.6))
        self.ax_main.add_patch(Circle((0, 0), self.pupil_radius, color='black'))

        # Crystalline lens
        lp = eye.lens_position
        lens_R = 8.0
        theta_l = np.linspace(-0.6, 0.6, 500)
        x_lf = lp - lens_R + lens_R * np.cos(theta_l)
        x_lb = lp + lens_R - lens_R * np.cos(theta_l)
        y_l = lens_R * np.sin(theta_l)
        self.ax_main.fill_betweenx(y_l, x_lf, x_lb, color='#76FF03', alpha=0.2)
        self.ax_main.plot(x_lf, y_l, '#76FF03', lw=1.5)
        self.ax_main.plot(x_lb, y_l, '#76FF03', lw=1.5)

        # Retina
        R_ret = abs(eye.R_retina)
        Cx = eye.axial_length + eye.R_retina   # center x
        x_r, y_r = self._smooth_arc(Cx, 0, R_ret, -1.2, 1.2)
        mask = (y_r > -13) & (y_r < 13)
        self.ax_main.plot(x_r[mask], y_r[mask], '#FF9100', lw=4)

        # Globe outline
        self.ax_main.add_patch(Circle((12, 0), 13, fill=False, edgecolor='#555', linestyle=':', lw=2))

    def _draw_rx_lens(self, vd, power, color, label, y_offset):
        """Draw a biconvex/biconcave lens shape."""
        lens_x = -vd
        half_diam = self.lens_diameter / 2
        y_lens = np.linspace(-half_diam, half_diam, 300)

        center_thickness = max(0.5, 1.0 + (power if power > 0 else 0) * 0.25)
        edge_thickness = max(0.5, 1.0 - (power if power < 0 else 0) * 0.25)
        sag = ((edge_thickness - center_thickness) / 2.0) * (y_lens / half_diam)**2
        x_front = lens_x - center_thickness/2.0 - sag
        x_back  = lens_x + center_thickness/2.0 + sag

        self.ax_main.fill_betweenx(y_lens, x_front, x_back, color=color, alpha=0.5)
        self.ax_main.plot(x_front, y_lens, color=color, lw=2)
        self.ax_main.plot(x_back, y_lens, color=color, lw=2)
        self.ax_main.text(lens_x, half_diam + y_offset, label, color=color, fontsize=10, ha='center')

    def draw_visor_system(self):
        # Visor Geometry (bulges left/away from eye)
        x_v = -self.visor_distance
        R_v = self.visor_R
        cx = x_v + R_v  # center of curvature to the right of the vertex
        theta_v = np.linspace(-0.4, 0.4, 300)
        x_visor = cx - R_v * np.cos(theta_v)
        y_visor = R_v * np.sin(theta_v)
        
        self.ax_main.plot(x_visor, y_visor, color='#80DEEA', lw=4, alpha=0.6)
        self.ax_main.text(x_v, 27, 'Motorcycle Visor', color='#80DEEA', fontsize=10, ha='center')

        # Prescription lens
        self._draw_rx_lens(self.lens_distance, self.lens_power, '#E040FB', 'Rx Insert', 2)

    def trace_rays(self):
        eye = self.eye
        y_max = self.lens_diameter / 2.2
        y_in = np.linspace(-y_max, y_max, 15)

        sph_c = eye.spherical_cornea if self.include_spherical else 0.0
        sph_l = eye.spherical_lens if self.include_spherical else 0.0

        # Correct visor prism: angular deviation (n-1)*y/R
        k_prism = (self.visor_n - 1.0) / self.visor_R  # rad/mm

        def trace(y0, wave='green'):
            if wave == 'red' and self.include_chromatic:
                nc, naq, nvit = eye.n_cornea_red, eye.n_aqueous_red, eye.n_vitreous_red
                flens = 1000.0/eye.lens_power_red
                col, alpha = '#FF5252', 0.5
            elif wave == 'blue' and self.include_chromatic:
                nc, naq, nvit = eye.n_cornea_blue, eye.n_aqueous_blue, eye.n_vitreous_blue
                flens = 1000.0/eye.lens_power_blue
                col, alpha = '#448AFF', 0.5
            else:
                nc, naq, nvit = eye.n_cornea, eye.n_aqueous, eye.n_vitreous
                flens = 1000.0/eye.lens_power
                col, alpha = '#FFEA00', 0.85

            M_c_front = refraction_matrix(1.0, nc, eye.R_cornea, sph_c)
            M_c_back = refraction_matrix(nc, naq, np.inf, 0.0)  # flat back surface
            M_eye_lens = thin_lens_matrix(flens, sph_l)

            segs = []

            # 1. Incoming parallel rays
            current_x = -self.visor_distance
            current_y = y0
            current_u = 0.0
            
            segs.append((-60, current_y, current_x, current_y))

            # Apply visor prism effect (now physically correct)
            current_u += k_prism * current_y

            # 2. Visor to Rx Lens
            lens_x = -self.lens_distance
            d_to_lens = lens_x - current_x
            y_hit = current_y + current_u * d_to_lens
            segs.append((current_x, current_y, lens_x, y_hit))

            # 3. Apply Rx Lens Refraction
            f_rx = 1000.0 / self.lens_power if self.lens_power != 0 else np.inf
            M_rx = thin_lens_matrix(f_rx, sph_l)
            v_out = M_rx(y_hit) @ np.array([y_hit, current_u])
            current_y, current_u = v_out[0], v_out[1]
            current_x = lens_x

            # 4. Rx Lens to Cornea
            d_c = 0.0 - current_x
            y_c_front = current_y + current_u * d_c
            segs.append((current_x, current_y, 0, y_c_front))

            # 5. Through Cornea
            y_c_in, u_c_in = M_c_front(y_c_front) @ np.array([y_c_front, current_u])
            y_c_back = y_c_in + u_c_in * (eye.cornea_thickness / nc)
            segs.append((0, y_c_in, eye.cornea_thickness, y_c_back))

            # 6. Aqueous to Eye Lens
            y_cb_in, u_cb_in = M_c_back(y_c_back) @ np.array([y_c_back, u_c_in])
            d_aq = eye.lens_position - eye.cornea_thickness
            y_lens_front = y_cb_in + u_cb_in * (d_aq / naq)
            segs.append((eye.cornea_thickness, y_cb_in, eye.lens_position, y_lens_front))

            # 7. Vitreous to Retina
            y_l_out, u_l_out = M_eye_lens(y_lens_front) @ np.array([y_lens_front, u_cb_in])
            d_vit = eye.axial_length - eye.lens_position
            y_retina = y_l_out + u_l_out * (d_vit / nvit)
            segs.append((eye.lens_position, y_l_out, eye.axial_length, y_retina))

            for (x1, y1, x2, y2) in segs:
                self.ax_main.plot([x1, x2], [y1, y2], color=col, alpha=alpha, lw=1.2)

        for y0 in y_in:
            trace(y0, 'green')
            if self.include_chromatic:
                trace(y0, 'red')
                trace(y0, 'blue')

    # --------------------------------------------------------------------------
    # HUD & Update
    # --------------------------------------------------------------------------
    def draw_hud(self):
        self.ax_info.clear()
        self.ax_info.axis('off')

        eye = self.eye
        vd_m = self.lens_distance / 1000.0
        F = self.lens_power

        # Vertex compensation
        Fc = F / (1 - vd_m * F) if (F != 0 and (1 - vd_m * F) != 0) else 0.0

        # Overall system effective power (at the eye's principal plane)
        total_sys_power = eye.total_paraxial_power() + Fc  # diopters

        # Focal length in the vitreous (where image forms)
        focus_dist = (eye.n_vitreous * 1000.0) / total_sys_power if total_sys_power != 0 else np.inf

        if focus_dist < eye.axial_length - 0.4:
            f_stat, f_col = 'Myopic Shift (Focus before retina)', '#FF5252'
        elif focus_dist > eye.axial_length + 0.4:
            f_stat, f_col = 'Hyperopic Shift (Focus behind retina)', '#FFAB40'
        else:
            f_stat, f_col = 'Optimal Focus', '#00E676'

        hud_text = f"""
EYE METRICS
━━━━━━━━━━━━━━━━━━━━━━━━
Condition:  {eye.condition.upper()}
Axial Len:  {eye.axial_length:.1f} mm

RX INSERT (PINK)
━━━━━━━━━━━━━━━━━━━━━━━━
Power:      {F:+.2f} D
Vertex (x): {self.lens_distance:.1f} mm

VERTEX CORRECTION
━━━━━━━━━━━━━━━━━━━━━━━━
Formula: Fc = F / (1 - xF)
Effective Corneal Power:
   {Fc:+.2f} D
"""
        self.ax_info.text(0.05, 0.95, hud_text, transform=self.ax_info.transAxes,
                          color='white', fontsize=11, va='top', fontfamily='monospace')

        self.ax_info.text(0.05, 0.40, f_stat, transform=self.ax_info.transAxes,
                          color=f_col, fontsize=12, fontweight='bold', va='top')

        controls = "[1/2/3] Eye | [C] Chrom | [P] Sphr | [Q] Quit"
        self.ax_info.text(0.05, 0.05, controls, transform=self.ax_info.transAxes,
                          color='#888', fontsize=10, va='top')

    def update(self, val):
        self.lens_distance = self.slider_vd.val
        self.lens_power = self.slider_lp.val

        # Ensure visor is always farther than the rx lens
        self.visor_distance = max(self.slider_vis.val, self.lens_distance + 2)

        self.lens_diameter = self.slider_diam.val

        # Update eye axial length from slider
        new_axl = self.slider_axl.val
        self.eye.set_axial_length(new_axl)

        # Plotting
        self.ax_main.clear()
        self.ax_main.set_xlim(-60, 40)
        self.ax_main.set_ylim(-30, 30)
        self.ax_main.set_aspect('equal')
        self.ax_main.grid(True, color='#222222', linestyle='--')
        self.ax_main.set_title("Helmet Visor Optics & Vertex Compensation", color='white', pad=20, fontsize=15)

        self.draw_eye()
        self.draw_visor_system()
        self.trace_rays()
        self.draw_hud()

        self.fig.canvas.draw_idle()

if __name__ == "__main__":
    sim = OpticalSimulator()
    plt.show()