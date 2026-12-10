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

def translation_matrix(d, n):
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
# Eye Model - High-Resolution Gullstrand
# ============================================================================
class EyeModel:
    def __init__(self, condition='normal'):
        self.n_air = 1.0
        self.R_cornea = 7.8          
        self.n_cornea = 1.376
        self.cornea_thickness = 0.5  

        self.n_aqueous = 1.336
        self.n_vitreous = 1.336

        self.lens_position = 4.0      
        self.lens_power = 20.0        

        # Axial length mapping
        conditions = {'normal': 24.0, 'myopia': 25.5, 'hyperopia': 22.5}
        self.axial_length = conditions.get(condition, 24.0)

        self.R_retina = -12.0         

        # Chromatic indices
        self.n_cornea_red, self.n_cornea_blue = 1.373, 1.379
        self.n_aqueous_red, self.n_aqueous_blue = 1.334, 1.338
        self.n_vitreous_red, self.n_vitreous_blue = 1.334, 1.338
        self.lens_power_red, self.lens_power_blue = 19.7, 20.3

        self.spherical_cornea = 0.0002
        self.spherical_lens = 0.0005
        self.condition = condition

    def total_paraxial_power(self):
        P_c = (self.n_cornea - self.n_air) / self.R_cornea * 1000 
        return P_c + self.lens_power

# ============================================================================
# Main Interactive Simulator
# ============================================================================
class OpticalSimulator:
    def __init__(self):
        self.eye = EyeModel('normal')
        self.lens_distance = 14.0        # Vertex distance (mm)
        self.visor_distance = 25.0       # Outer motorcycle visor distance
        self.lens_power = -8.0           # D (Starting with Wikipedia Example)
        self.lens_diameter = 40.0        # mm

        self.include_chromatic = False
        self.include_spherical = False

        # Apply styling for visual clarity
        plt.style.use('dark_background')
        
        self.fig = plt.figure(figsize=(18, 9))
        gs = self.fig.add_gridspec(1, 2, width_ratios=[3.5, 1])
        self.ax_main = self.fig.add_subplot(gs[0])
        self.ax_info = self.fig.add_subplot(gs[1])
        self.ax_info.axis('off')
        
        plt.subplots_adjust(left=0.05, bottom=0.25, right=0.98, top=0.95, wspace=0.05)

        self._setup_ui()
        self.fig.canvas.mpl_connect('key_press_event', self.on_key)
        self.update(None)

    def _setup_ui(self):
        slider_color = '#4CAF50'
        
        # Position sliders
        self.ax_vd = plt.axes([0.1, 0.14, 0.3, 0.02])
        self.ax_lp = plt.axes([0.1, 0.09, 0.3, 0.02])
        self.ax_vis = plt.axes([0.5, 0.14, 0.3, 0.02])
        self.ax_diam = plt.axes([0.5, 0.09, 0.3, 0.02])

        self.slider_vd = Slider(self.ax_vd, 'Vertex Dist (mm)', 5, 25, valinit=self.lens_distance, valstep=0.5, color=slider_color)
        self.slider_lp = Slider(self.ax_lp, 'Lens Power (D)', -15, 10, valinit=self.lens_power, valstep=0.25, color=slider_color)
        self.slider_vis = Slider(self.ax_vis, 'Visor Dist (mm)', 15, 50, valinit=self.visor_distance, valstep=0.5, color=slider_color)
        self.slider_diam = Slider(self.ax_diam, 'Lens Diam (mm)', 20, 70, valinit=self.lens_diameter, valstep=1, color=slider_color)

        for s in [self.slider_vd, self.slider_lp, self.slider_vis, self.slider_diam]:
            s.on_changed(self.update)

        # Reset button
        self.ax_reset = plt.axes([0.85, 0.09, 0.08, 0.05])
        self.btn_reset = Button(self.ax_reset, 'Reset Config', color='#333', hovercolor='#555')
        self.btn_reset.on_clicked(self.reset)

    def reset(self, event):
        self.slider_vd.set_val(14.0)
        self.slider_lp.set_val(-8.0)
        self.slider_vis.set_val(25.0)
        self.slider_diam.set_val(40.0)
        self.eye = EyeModel('normal')
        self.include_chromatic = False
        self.include_spherical = False
        self.update(None)

    def on_key(self, event):
        if event.key == 'q': plt.close('all'); return
        elif event.key == '1': self.eye = EyeModel('normal'); self.update(None)
        elif event.key == '2': self.eye = EyeModel('myopia'); self.update(None)
        elif event.key == '3': self.eye = EyeModel('hyperopia'); self.update(None)
        elif event.key == 'c': self.include_chromatic = not self.include_chromatic; self.update(None)
        elif event.key == 'p': self.include_spherical = not self.include_spherical; self.update(None)

    def update(self, val):
        self.lens_distance = self.slider_vd.val
        self.lens_power = self.slider_lp.val
        self.visor_distance = max(self.slider_vis.val, self.lens_distance + 2) # Ensure visor is ahead of lens
        self.lens_diameter = self.slider_diam.val

        self.ax_main.clear()
        self.ax_main.set_xlim(-50, 40)
        self.ax_main.set_ylim(-30, 30)
        self.ax_main.set_aspect('equal')
        self.ax_main.grid(True, color='#222222', linestyle='--')
        self.ax_main.set_title("Optical Ray Trace & Vertex Analysis", color='white', pad=20, fontsize=14)

        self.draw_eye()
        self.draw_visor_system()
        self.trace_rays()
        self.draw_hud()
        
        self.fig.canvas.draw_idle()

    def _smooth_arc(self, cx, cy, R, theta_start, theta_end, points=1000):
        """Helper for perfectly smooth arcs."""
        theta = np.linspace(theta_start, theta_end, points)
        return cx + R * np.cos(theta), cy + R * np.sin(theta)

    def draw_eye(self):
        eye = self.eye
        # High-res Cornea
        Rc = eye.R_cornea
        theta_max = np.arcsin(6.5 / Rc)
        x_c, y_c = self._smooth_arc(-Rc, 0, Rc, -theta_max, theta_max)
        self.ax_main.plot(x_c, y_c, color='#00E5FF', lw=3)
        
        x_c_back, y_c_back = self._smooth_arc(-Rc, 0, Rc - eye.cornea_thickness, -theta_max, theta_max)
        self.ax_main.plot(x_c_back, y_c_back, color='#00E5FF', lw=1, alpha=0.5)

        # Iris and Pupil
        self.ax_main.add_patch(Circle((0, 0), 3.5, color='#8B4513', alpha=0.6))
        self.ax_main.add_patch(Circle((0, 0), 1.8, color='black'))

        # Crystalline Lens
        lp = eye.lens_position
        lens_R = 8.0
        theta_l = np.linspace(-0.6, 0.6, 500)
        x_lf = lp - lens_R + lens_R * np.cos(theta_l)
        x_lb = lp + lens_R - lens_R * np.cos(theta_l)
        y_l = lens_R * np.sin(theta_l)
        
        self.ax_main.fill_betweenx(y_l, x_lf, x_lb, color='#76FF03', alpha=0.2)
        self.ax_main.plot(x_lf, y_l, '#76FF03', lw=1.5)
        self.ax_main.plot(x_lb, y_l, '#76FF03', lw=1.5)

        # High-res Retina
        R_ret = abs(eye.R_retina)
        Cx = eye.axial_length + eye.R_retina 
        x_r, y_r = self._smooth_arc(Cx, 0, R_ret, -1.2, 1.2)
        mask = (y_r > -13) & (y_r < 13)
        self.ax_main.plot(x_r[mask], y_r[mask], '#FF9100', lw=4)

        # Sclera
        self.ax_main.add_patch(Circle((12, 0), 13, fill=False, edgecolor='#555', linestyle=':', lw=2))

    def draw_visor_system(self):
        # 1. Main Helmet Visor
        x_v = -self.visor_distance
        x_visor, y_visor = self._smooth_arc(x_v - 20, -2, 35.0, -0.8, 0.8)
        self.ax_main.plot(x_visor, y_visor, color='#B0BEC5', lw=5, alpha=0.4)
        self.ax_main.text(x_v, 22, 'Outer Visor', color='#B0BEC5', fontsize=10, ha='center')

        # 2. Prescription Optical Insert (Pin-lock integration proxy)
        vd = self.lens_distance
        lens_x = -vd
        half_diam = self.lens_diameter / 2
        
        # Calculate slight physical curvature based on power
        y_lens = np.linspace(-half_diam, half_diam, 500)
        sag = 0.1 * np.sign(self.lens_power) * (y_lens**2) / 100 
        x_lens = lens_x + sag
        
        self.ax_main.plot(x_lens, y_lens, color='#E040FB', lw=6, alpha=0.7)
        self.ax_main.text(lens_x, half_diam + 2, 'Rx Insert', color='#E040FB', fontsize=10, ha='center')

        # Dimensional markers
        self.ax_main.annotate('', xy=(0, -25), xytext=(lens_x, -25), arrowprops=dict(arrowstyle='<->', color='white'))
        self.ax_main.text(lens_x/2, -23, f'{vd:.1f}mm', color='white', ha='center', fontsize=9)

    def trace_rays(self):
        eye = self.eye
        vd = self.lens_distance
        lens_x = -vd
        f_rx = 1000.0 / self.lens_power if self.lens_power != 0 else np.inf

        y_max = self.lens_diameter / 2.2 # Keep rays within bounds
        y_in = np.linspace(-y_max, y_max, 15)

        sph_c = eye.spherical_cornea if self.include_spherical else 0.0
        sph_l = eye.spherical_lens if self.include_spherical else 0.0

        def trace(y0, wave='green'):
            # Chromatic dispersion definitions
            if wave == 'red' and self.include_chromatic:
                nc, naq, nvit, flens = eye.n_cornea_red, eye.n_aqueous_red, eye.n_vitreous_red, 1000.0/eye.lens_power_red
                col, alpha = '#FF5252', 0.5
            elif wave == 'blue' and self.include_chromatic:
                nc, naq, nvit, flens = eye.n_cornea_blue, eye.n_aqueous_blue, eye.n_vitreous_blue, 1000.0/eye.lens_power_blue
                col, alpha = '#448AFF', 0.5
            else:
                nc, naq, nvit, flens = eye.n_cornea, eye.n_aqueous, eye.n_vitreous, 1000.0/eye.lens_power
                col, alpha = '#FFEA00', 0.85

            M_rx = thin_lens_matrix(f_rx, sph_l)
            M_c_front = refraction_matrix(1.0, nc, eye.R_cornea, sph_c)
            M_c_back = refraction_matrix(nc, naq, np.inf)
            M_lens = thin_lens_matrix(flens, sph_l)

            segs = []
            
            # 1. To Rx Insert
            segs.append((-50, y0, lens_x, y0))
            
            # 2. Rx to Cornea
            y_rx_out, u_rx_out = M_rx(y0) @ np.array([y0, 0.0])
            y_c_front = y_rx_out + u_rx_out * (0 - lens_x)
            segs.append((lens_x, y_rx_out, 0, y_c_front))

            # 3. Through Cornea
            y_c_in, u_c_in = M_c_front(y_c_front) @ np.array([y_c_front, u_rx_out])
            y_c_back = y_c_in + u_c_in * (eye.cornea_thickness / nc)
            segs.append((0, y_c_in, eye.cornea_thickness, y_c_back))

            # 4. Aqueous to Lens
            y_cb_in, u_cb_in = M_c_back(y_c_back) @ np.array([y_c_back, u_c_in])
            d_aq = eye.lens_position - eye.cornea_thickness
            y_lens_front = y_cb_in + u_cb_in * (d_aq / naq)
            segs.append((eye.cornea_thickness, y_cb_in, eye.lens_position, y_lens_front))

            # 5. Vitreous to Retina
            y_l_out, u_l_out = M_lens(y_lens_front) @ np.array([y_lens_front, u_cb_in])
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

    def draw_hud(self):
        self.ax_info.clear()
        self.ax_info.axis('off')

        F = self.lens_power
        vd_m = self.lens_distance / 1000.0  # Convert to meters for formula
        
        # Exact Wikipedia Vertex Formula: Fc = F / (1 - xF)
        x_shift = vd_m  
        if F != 0 and (1 - x_shift * F) != 0:
            Fc = F / (1 - x_shift * F)
        else:
            Fc = 0.0

        # Determine Focus State
        total_sys_power = self.eye.total_paraxial_power() + F
        focus_dist = 1000.0 / total_sys_power if total_sys_power != 0 else np.inf
        
        if focus_dist < self.eye.axial_length - 0.4:
            f_stat, f_col = 'Myopic Shift\n(Focus before retina)', '#FF5252'
        elif focus_dist > self.eye.axial_length + 0.4:
            f_stat, f_col = 'Hyperopic Shift\n(Focus behind retina)', '#FFAB40'
        else:
            f_stat, f_col = 'Optimal Focus', '#00E676'

        hud_text = f"""
SYSTEM METRICS
━━━━━━━━━━━━━━━━━━━━━━━━━━
Eye Condition: {self.eye.condition.upper()}
Axial Length:  {self.eye.axial_length} mm

VISOR / INSERT GEOMETRY
━━━━━━━━━━━━━━━━━━━━━━━━━━
Visor Dist:    {self.visor_distance:.1f} mm
Insert VD:     {self.lens_distance:.1f} mm

VERTEX CORRECTION ($F_c$)
━━━━━━━━━━━━━━━━━━━━━━━━━━
Original Lens ($F$): {F:+.2f} D
Shift distance ($x$): {vd_m:.3f} m

Formula: $F_c = F / (1 - xF)$
Corneal Equiv: {Fc:+.2f} D

OPTICAL STATUS
━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        self.ax_info.text(0.05, 0.95, hud_text, transform=self.ax_info.transAxes,
                          color='white', fontsize=12, va='top', fontfamily='monospace')
        
        self.ax_info.text(0.05, 0.35, f_stat, transform=self.ax_info.transAxes,
                          color=f_col, fontsize=14, fontweight='bold', va='top')

        controls = (
            "HOTKEYS:\n"
            "[1/2/3] Change Eye Model\n"
            "[C] Toggle Chromatic Ab.\n"
            "[P] Toggle Spherical Ab.\n"
            "[Q] Quit Simulation"
        )
        self.ax_info.text(0.05, 0.15, controls, transform=self.ax_info.transAxes,
                          color='#888', fontsize=10, va='top')

if __name__ == "__main__":
    sim = OpticalSimulator()
    plt.show()