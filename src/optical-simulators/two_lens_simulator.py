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
    """Free-space propagation (d in mm, n refractive index)."""
    return np.array([[1, d / n],
                     [0, 1]], dtype=float)

def thin_lens_matrix_power(power, spherical_coeff=0.0):
    """
    Thin lens from power in dioptres (P = 1000/f mm).
    Returns a function of y that gives the 2x2 matrix.
    """
    if power == 0:
        return lambda y: np.eye(2)
    def mat(y):
        f_eff = 1000.0 / power if (spherical_coeff == 0 or y == 0) else 1000.0 / (power * (1 + spherical_coeff * y**2))
        return np.array([[1, 0],
                         [-1 / f_eff, 1]], dtype=float)
    return mat

# ---------------------------------------------------------------------------
# Progressive power profile helper
# ---------------------------------------------------------------------------
def make_progressive_func(base_power, add_power, lens_diameter, transition_centre=0.0, transition_width=5.0):
    """
    Returns a function P(y) for a progressive lens.
    base_power : distance power (top of lens) [D]
    add_power  : addition for near (bottom) [D]
    lens_diameter : full height of the lens [mm] (used for clamping)
    transition_centre : y-position where power is halfway [mm] (0 = centre)
    transition_width : width of transition [mm]
    Power varies smoothly from base_power (at y = +lens_diameter/2) to base_power+add_power (at -lens_diameter/2).
    """
    half = lens_diameter / 2.0
    def P(y):
        # Clamp y to lens extent
        y_clamped = np.clip(y, -half, half)
        # Logistic sigmoid from top (+half) to bottom (-half)
        # P(distance) at y=+half, P(near) at y=-half
        s = 1.0 / (1.0 + np.exp((y_clamped - transition_centre) / (transition_width / 4.0)))
        # s = 0 at -inf (bottom) -> 1 at +inf (top). We want bottom (near) = base+add, top (distance) = base.
        return base_power + add_power * (1.0 - s)  # s=1 top -> P=base; s=0 bottom -> P=base+add
    return P

# ============================================================================
# Eye Model - High-Resolution Gullstrand (unchanged, but now uses power functions)
# ============================================================================
class EyeModel:
    def __init__(self, condition='normal', axial_length=None):
        self.n_air = 1.0
        self.R_cornea = 7.8          # mm
        self.n_cornea = 1.376
        self.cornea_thickness = 0.5  # mm

        self.n_aqueous = 1.336
        self.n_vitreous = 1.336

        self.lens_position = 4.0     # mm behind cornea vertex
        self.lens_power = 20.0       # D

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
        self.lens_power_red, self.lens_power_blue = 19.7, 20.3  # D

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
        P_c = (self.n_cornea - self.n_air) / self.R_cornea * 1000  # D
        return P_c + self.lens_power

# ============================================================================
# Main Interactive Simulator
# ============================================================================
class OpticalSimulator:
    def __init__(self):
        self.eye = EyeModel('normal')
        
        # Lens 1 parameters
        self.lens1_distance = 18.0       # mm, vertex distance (positive)
        self.lens1_power = -4.0          # D (distance power when progressive)
        self.lens1_add = 0.0             # D addition for near
        self.lens1_progressive = False

        # Lens 2 parameters
        self.lens2_distance = 12.0       # mm
        self.lens2_power = -4.0          # D
        self.lens2_add = 0.0
        self.lens2_progressive = False

        self.visor_distance = 28.0       # mm, vertex distance of visor
        self.lens_diameter = 40.0        # mm

        # Visor parameters for prism effect
        self.visor_R = 150.0             # mm radius of curvature
        self.visor_thickness = 2.0       # mm
        self.visor_n = 1.49              # typical polycarbonate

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
        plt.subplots_adjust(left=0.05, bottom=0.40, right=0.98, top=0.95, wspace=0.05)

        self._setup_ui()
        self.fig.canvas.mpl_connect('key_press_event', self.on_key)
        self.update(None)

    def _setup_ui(self):
        # Existing sliders
        self.ax_vd1   = plt.axes([0.08, 0.28, 0.22, 0.02])
        self.ax_lp1   = plt.axes([0.08, 0.22, 0.22, 0.02])
        self.ax_add1  = plt.axes([0.08, 0.16, 0.22, 0.02])
        self.ax_vd2   = plt.axes([0.38, 0.28, 0.22, 0.02])
        self.ax_lp2   = plt.axes([0.38, 0.22, 0.22, 0.02])
        self.ax_add2  = plt.axes([0.38, 0.16, 0.22, 0.02])
        self.ax_vis   = plt.axes([0.68, 0.28, 0.18, 0.02])
        self.ax_diam  = plt.axes([0.68, 0.22, 0.18, 0.02])
        self.ax_axl   = plt.axes([0.08, 0.08, 0.22, 0.02])

        # Sliders
        self.slider_vd1 = Slider(self.ax_vd1, 'L1 VD (mm)', 5, 60, valinit=self.lens1_distance, valstep=0.5, color='#E040FB')
        self.slider_lp1 = Slider(self.ax_lp1, 'L1 Pwr (D)', -20, 20, valinit=self.lens1_power, valstep=0.25, color='#E040FB')
        self.slider_add1= Slider(self.ax_add1,'L1 Add (D)', 0, 4, valinit=self.lens1_add, valstep=0.25, color='#E040FB')
        self.slider_vd2 = Slider(self.ax_vd2, 'L2 VD (mm)', 5, 60, valinit=self.lens2_distance, valstep=0.5, color='#00B0FF')
        self.slider_lp2 = Slider(self.ax_lp2, 'L2 Pwr (D)', -20, 20, valinit=self.lens2_power, valstep=0.25, color='#00B0FF')
        self.slider_add2= Slider(self.ax_add2,'L2 Add (D)', 0, 4, valinit=self.lens2_add, valstep=0.25, color='#00B0FF')
        self.slider_vis = Slider(self.ax_vis, 'Visor Dist', 20, 200, valinit=self.visor_distance, valstep=0.5, color='#B0BEC5')
        self.slider_diam= Slider(self.ax_diam, 'Lens Diam', 20, 80, valinit=self.lens_diameter, valstep=1, color='#B0BEC5')
        self.slider_axl = Slider(self.ax_axl, 'Axial Len', 20, 28, valinit=self.eye.axial_length, valstep=0.1, color='#FFD54F')

        sliders = [self.slider_vd1, self.slider_lp1, self.slider_add1,
                   self.slider_vd2, self.slider_lp2, self.slider_add2,
                   self.slider_vis, self.slider_diam, self.slider_axl]
        for s in sliders:
            s.on_changed(self.update)

        # Progressive toggle buttons
        self.ax_prog1 = plt.axes([0.08, 0.12, 0.10, 0.03])
        self.btn_prog1 = Button(self.ax_prog1, 'Prog L1', color='#444', hovercolor='#666')
        self.btn_prog1.on_clicked(lambda e: self.toggle_progressive(1))
        self.ax_prog2 = plt.axes([0.38, 0.12, 0.10, 0.03])
        self.btn_prog2 = Button(self.ax_prog2, 'Prog L2', color='#444', hovercolor='#666')
        self.btn_prog2.on_clicked(lambda e: self.toggle_progressive(2))

        # Reset button
        self.ax_reset = plt.axes([0.88, 0.16, 0.08, 0.08])
        self.btn_reset = Button(self.ax_reset, 'Reset', color='#333', hovercolor='#555')
        self.btn_reset.on_clicked(self.reset)

    def toggle_progressive(self, lens_num):
        if lens_num == 1:
            self.lens1_progressive = not self.lens1_progressive
            self.btn_prog1.color = '#E040FB' if self.lens1_progressive else '#444'
        else:
            self.lens2_progressive = not self.lens2_progressive
            self.btn_prog2.color = '#00B0FF' if self.lens2_progressive else '#444'
        self.update(None)

    def reset(self, event):
        self.slider_vd1.set_val(18.0)
        self.slider_lp1.set_val(-4.0)
        self.slider_add1.set_val(0.0)
        self.slider_vd2.set_val(12.0)
        self.slider_lp2.set_val(-4.0)
        self.slider_add2.set_val(0.0)
        self.slider_vis.set_val(28.0)
        self.slider_diam.set_val(40.0)
        self.slider_axl.set_val(24.0)
        self.lens1_progressive = False
        self.lens2_progressive = False
        self.btn_prog1.color = '#444'
        self.btn_prog2.color = '#444'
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
    # Build lens power functions from current slider values
    # --------------------------------------------------------------------------
    def _get_lens_power_funcs(self):
        """Return a list of dicts with 'x' (mm) and 'power_func' (callable) for each lens."""
        lenses = []
        # Lens 1
        if self.lens1_progressive and self.lens1_add > 0:
            pf1 = make_progressive_func(self.lens1_power, self.lens1_add, self.lens_diameter)
        else:
            pf1 = lambda y, p=self.lens1_power: p
        lenses.append({'x': -self.lens1_distance, 'power_func': pf1, 'color': '#E040FB', 'label': 'Lens 1', 'progressive': self.lens1_progressive})

        # Lens 2
        if self.lens2_progressive and self.lens2_add > 0:
            pf2 = make_progressive_func(self.lens2_power, self.lens2_add, self.lens_diameter)
        else:
            pf2 = lambda y, p=self.lens2_power: p
        lenses.append({'x': -self.lens2_distance, 'power_func': pf2, 'color': '#00B0FF', 'label': 'Lens 2', 'progressive': self.lens2_progressive})

        # Sort by x (most negative first)
        lenses.sort(key=lambda l: l['x'])
        return lenses

    # --------------------------------------------------------------------------
    # Ray‑tracing engine (single ray from visor plane to retina)
    # --------------------------------------------------------------------------
    def trace_single_ray(self, y_visor, u_visor=0.0, wavelength='green'):
        """
        Trace a ray from the visor plane (x = -visor_distance) to the retina.
        Returns y_retina (mm) or None if blocked.
        """
        eye = self.eye
        visor_x = -self.visor_distance

        # Chromatic parameters
        if wavelength == 'red' and self.include_chromatic:
            nc, naq, nvit = eye.n_cornea_red, eye.n_aqueous_red, eye.n_vitreous_red
            flens = 1000.0 / eye.lens_power_red
        elif wavelength == 'blue' and self.include_chromatic:
            nc, naq, nvit = eye.n_cornea_blue, eye.n_aqueous_blue, eye.n_vitreous_blue
            flens = 1000.0 / eye.lens_power_blue
        else:
            nc, naq, nvit = eye.n_cornea, eye.n_aqueous, eye.n_vitreous
            flens = 1000.0 / eye.lens_power

        # Spherical aberration coefficients
        sph_c = eye.spherical_cornea if self.include_spherical else 0.0
        sph_l = eye.spherical_lens if self.include_spherical else 0.0

        # Visor prism coefficient
        k_prism = (self.visor_n - 1.0) * self.visor_thickness / (self.visor_R**2)

        y, u = y_visor, u_visor
        x = visor_x

        # Apply visor prism (thin element)
        u += k_prism * y

        # Rx lenses
        lenses = self._get_lens_power_funcs()
        for l in lenses:
            d = l['x'] - x
            if d < 0:
                continue
            y = y + u * d
            x = l['x']
            # Apply thin lens with local power
            P = l['power_func'](y)  # dioptres
            if P != 0:
                u = u - y * P / 1000.0  # since f(mm) = 1000/P
            # No aperture check here for ray‑tracing (we'll check for FOV separately)

        # To cornea (x=0)
        d_c = 0.0 - x
        y_c_front = y + u * d_c

        # Cornea front refraction
        M_cf = refraction_matrix(1.0, nc, eye.R_cornea, sph_c)
        v = M_cf(y_c_front) @ np.array([y_c_front, u])
        y_c_in, u_c_in = v[0], v[1]

        # Inside cornea
        y_c_back = y_c_in + u_c_in * (eye.cornea_thickness / nc)
        # Cornea back
        M_cb = refraction_matrix(nc, naq, np.inf, 0.0)
        v2 = M_cb(y_c_back) @ np.array([y_c_back, u_c_in])
        y_aq, u_aq = v2[0], v2[1]

        # Aqueous to eye lens
        d_aq = eye.lens_position - eye.cornea_thickness
        y_lens_front = y_aq + u_aq * (d_aq / naq)
        # Eye lens (crystalline)
        M_lens = thin_lens_matrix_power(eye.lens_power, sph_l)  # fixed power for eye
        v3 = M_lens(y_lens_front) @ np.array([y_lens_front, u_aq])
        y_l_out, u_l_out = v3[0], v3[1]

        # Vitreous to retina
        d_vit = eye.axial_length - eye.lens_position
        y_ret = y_l_out + u_l_out * (d_vit / nvit)
        return y_ret

    # --------------------------------------------------------------------------
    # Blur radius (ray‑traced)
    # --------------------------------------------------------------------------
    def compute_blur_radius(self):
        """
        On‑axis point at infinity: sample rays across the visor plane,
        keep only those that pass through the pupil (|y_cornea| <= pupil_radius),
        and return half the spread on the retina.
        """
        try:
            visor_x = -self.visor_distance
            half_diam = self.lens_diameter / 2.0
            # We'll sample many y_visor positions
            y_samples = np.linspace(-half_diam, half_diam, 101)
            y_ret_values = []
            for yv in y_samples:
                # Quick estimate of y at cornea to check pupil
                # We'll do a mini‑trace up to cornea only
                y = yv
                u = 0.0
                x = visor_x
                k_prism = (self.visor_n - 1.0) * self.visor_thickness / (self.visor_R**2)
                u += k_prism * y
                lenses = self._get_lens_power_funcs()
                for l in lenses:
                    d = l['x'] - x
                    if d < 0: continue
                    y = y + u * d
                    x = l['x']
                    P = l['power_func'](y)
                    if P != 0:
                        u = u - y * P / 1000.0
                d_c = 0.0 - x
                y_cornea = y + u * d_c
                if abs(y_cornea) <= self.pupil_radius:
                    # Trace fully to retina
                    y_ret = self.trace_single_ray(yv, 0.0)
                    if y_ret is not None:
                        y_ret_values.append(y_ret)
            if len(y_ret_values) == 0:
                return 0.0
            # Blur radius = half the peak‑to‑valley (or RMS radius)
            return (max(y_ret_values) - min(y_ret_values)) / 2.0
        except:
            return 0.0

    # --------------------------------------------------------------------------
    # Field of view (ray‑traced chief ray)
    # --------------------------------------------------------------------------
    def compute_fov_half(self):
        """
        Maximum half‑field angle (degrees) for which a chief ray from infinity
        can pass through all lenses without vignetting.
        We launch rays backwards from the pupil centre (0,0) with varying angle.
        """
        try:
            lenses = self._get_lens_power_funcs()
            lens_radius = self.lens_diameter / 2.0
            visor_x = -self.visor_distance

            def chief_ray_passes(u0):
                # u0 is the angle (in radians) at the pupil centre, positive means ray goes upward.
                # Ray starts at (0,0) going backwards (negative x direction).
                y, u = 0.0, u0
                x = 0.0
                # Backwards through eye is not needed; we start at cornea plane.
                # The lenses are in front of cornea, so we go negative x.
                # Sort lenses by x ascending? They are placed at negative x.
                # We'll go from cornea towards visor (decreasing x).
                # Actually, lenses are at negative x; we need to propagate from x=0 to x = -visor_distance.
                # The list is sorted by x (most negative first). To go from 0 to -visor,
                # we need to step through lenses in increasing negative order (i.e., x from 0 down).
                # We'll sort them in order of increasing |x| from the eye.
                lenses_sorted = sorted(lenses, key=lambda l: abs(l['x']))  # closest to eye first
                for l in lenses_sorted:
                    d = l['x'] - x  # negative (since l['x'] < 0)
                    # translation
                    y = y + u * d
                    x = l['x']
                    # Check lens aperture
                    if abs(y) > lens_radius:
                        return False
                    # Apply lens (reverse direction: when going backwards, the lens matrix is the same because thin lens is symmetric)
                    P = l['power_func'](y)
                    if P != 0:
                        u = u - y * P / 1000.0
                # After last lens, propagate to visor plane
                d_visor = visor_x - x  # negative
                y_visor = y + u * d_visor
                # We don't need to check visor aperture, but can if desired.
                return True

            # Binary search for max angle (rad)
            theta_max = 0.0
            theta_high = 1.5  # rad (~86°)
            if chief_ray_passes(theta_high):
                theta_max = theta_high
            else:
                theta_low = 0.0
                for _ in range(25):
                    mid = (theta_low + theta_high) / 2
                    if chief_ray_passes(mid):
                        theta_low = mid
                    else:
                        theta_high = mid
                theta_max = theta_low
            return np.degrees(theta_max)
        except:
            return 0.0

    # --------------------------------------------------------------------------
    # Drawing functions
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

        self.ax_main.add_patch(Circle((0, 0), 3.5, color='#8B4513', alpha=0.6))
        self.ax_main.add_patch(Circle((0, 0), self.pupil_radius, color='black'))

        lp = eye.lens_position
        lens_R = 8.0
        theta_l = np.linspace(-0.6, 0.6, 500)
        x_lf = lp - lens_R + lens_R * np.cos(theta_l)
        x_lb = lp + lens_R - lens_R * np.cos(theta_l)
        y_l = lens_R * np.sin(theta_l)
        self.ax_main.fill_betweenx(y_l, x_lf, x_lb, color='#76FF03', alpha=0.2)
        self.ax_main.plot(x_lf, y_l, '#76FF03', lw=1.5)
        self.ax_main.plot(x_lb, y_l, '#76FF03', lw=1.5)

        R_ret = abs(eye.R_retina)
        Cx = eye.axial_length + eye.R_retina
        x_r, y_r = self._smooth_arc(Cx, 0, R_ret, -1.2, 1.2)
        mask = (y_r > -13) & (y_r < 13)
        self.ax_main.plot(x_r[mask], y_r[mask], '#FF9100', lw=4)

        self.ax_main.add_patch(Circle((12, 0), 13, fill=False, edgecolor='#555', linestyle=':', lw=2))

    def _draw_rx_lens(self, lens_data, y_offset):
        """Draw a biconvex/concave lens shape. If progressive, show gradient and labels."""
        lens_x = lens_data['x']
        color = lens_data['color']
        label = lens_data['label']
        progressive = lens_data.get('progressive', False)
        half_diam = self.lens_diameter / 2
        y_lens = np.linspace(-half_diam, half_diam, 300)

        # Thickness variation (cosmetic)
        centre_thickness = max(0.5, 1.0 + (self.lens1_power if '1' in label else self.lens2_power if '2' in label else 0) * 0.25)
        edge_thickness = max(0.5, 1.0 - (self.lens1_power if '1' in label else self.lens2_power if '2' in label else 0) * 0.25)
        sag = ((edge_thickness - centre_thickness) / 2.0) * (y_lens / half_diam)**2
        x_front = lens_x - centre_thickness/2.0 - sag
        x_back  = lens_x + centre_thickness/2.0 + sag

        if progressive:
            # Draw with gradient from top to bottom
            # Simulate with a few patches using a colormap
            from matplotlib.colors import LinearSegmentedColormap
            cmap = LinearSegmentedColormap.from_list('prog', [color, '#ffffff', color])
            norm = plt.Normalize(-half_diam, half_diam)
            for i in range(len(y_lens)-1):
                ymid = (y_lens[i] + y_lens[i+1]) / 2
                c = cmap(norm(ymid))
                self.ax_main.fill_betweenx([y_lens[i], y_lens[i+1]],
                                           [x_front[i], x_front[i+1]],
                                           [x_back[i], x_back[i+1]],
                                           color=c, alpha=0.7)
            # Draw edges
            self.ax_main.plot(x_front, y_lens, color=color, lw=2)
            self.ax_main.plot(x_back, y_lens, color=color, lw=2)
            # Labels for distance/near
            self.ax_main.text(lens_x, half_diam + 1, 'Dist', color='white', fontsize=8, ha='center')
            self.ax_main.text(lens_x, -half_diam - 1, 'Near', color='white', fontsize=8, ha='center')
        else:
            self.ax_main.fill_betweenx(y_lens, x_front, x_back, color=color, alpha=0.5)
            self.ax_main.plot(x_front, y_lens, color=color, lw=2)
            self.ax_main.plot(x_back, y_lens, color=color, lw=2)
        self.ax_main.text(lens_x, half_diam + y_offset, label, color=color, fontsize=9, ha='center')

    def draw_visor_system(self):
        x_v = -self.visor_distance
        R_v = self.visor_R
        theta_v = np.linspace(-0.5, 0.5, 300)
        x_visor = (x_v + R_v) - R_v * np.cos(theta_v)
        y_visor = R_v * np.sin(theta_v)
        self.ax_main.plot(x_visor, y_visor, color='#80DEEA', lw=4, alpha=0.6)
        self.ax_main.text(x_v, 27, 'Visor', color='#80DEEA', fontsize=10, ha='center')

        lenses = self._get_lens_power_funcs()
        # Sort for drawing (closest to eye first)
        lenses_draw = sorted(lenses, key=lambda l: l['x'], reverse=True)  # most positive (closest to eye) first
        for i, ldata in enumerate(lenses_draw):
            self._draw_rx_lens(ldata, 2 + i*2)

    def trace_rays(self):
        eye = self.eye
        y_max = self.lens_diameter / 2.2
        y_in = np.linspace(-y_max, y_max, 15)

        sph_c = eye.spherical_cornea if self.include_spherical else 0.0
        sph_l = eye.spherical_lens if self.include_spherical else 0.0

        for y0 in y_in:
            self._trace_one_ray_group(y0)

    def _trace_one_ray_group(self, y0):
        """Trace a single ray at y0 for all required wavelengths, and plot."""
        eye = self.eye
        colors = {'green': ('#FFEA00', 0.85),
                  'red'  : ('#FF5252', 0.5),
                  'blue' : ('#448AFF', 0.5)}
        waves = ['green']
        if self.include_chromatic:
            waves += ['red', 'blue']

        for w in waves:
            col, alpha = colors[w]
            y_ret = self.trace_single_ray(y0, 0.0, w)
            # We could reconstruct the whole path for plotting,
            # but the existing trace_single_ray doesn't return intermediate points.
            # Instead, we'll re‑implement the path collection for plotting (keep original logic).
            # For brevity, we'll reuse the old trace_rays logic adapted for progressive.
            self._plot_ray_path(y0, w, col, alpha)

    def _plot_ray_path(self, y0, wavelength, col, alpha):
        """Plot the ray path from visor to retina for a given y0 and wavelength."""
        eye = self.eye
        visor_x = -self.visor_distance
        k_prism = (self.visor_n - 1.0) * self.visor_thickness / (self.visor_R**2)

        # Chromatic/aberration params
        if wavelength == 'red':
            nc, naq, nvit = eye.n_cornea_red, eye.n_aqueous_red, eye.n_vitreous_red
            flens = 1000.0 / eye.lens_power_red
        elif wavelength == 'blue':
            nc, naq, nvit = eye.n_cornea_blue, eye.n_aqueous_blue, eye.n_vitreous_blue
            flens = 1000.0 / eye.lens_power_blue
        else:
            nc, naq, nvit = eye.n_cornea, eye.n_aqueous, eye.n_vitreous
            flens = 1000.0 / eye.lens_power
        sph_c = eye.spherical_cornea if self.include_spherical else 0.0
        sph_l = eye.spherical_lens if self.include_spherical else 0.0

        y, u = y0, 0.0
        x = visor_x
        segs = []
        # Visor prism
        u_after_prism = u + k_prism * y
        segs.append((x, y, x, y))  # just a point

        lenses = self._get_lens_power_funcs()
        for l in lenses:
            d = l['x'] - x
            y_hit = y + u_after_prism * d
            segs.append((x, y, l['x'], y_hit))
            # Apply thin lens
            P = l['power_func'](y_hit)
            if P != 0:
                u_hit = u_after_prism - y_hit * P / 1000.0
            else:
                u_hit = u_after_prism
            x, y, u_after_prism = l['x'], y_hit, u_hit

        # To cornea
        d_c = 0.0 - x
        y_c_front = y + u_after_prism * d_c
        segs.append((x, y, 0, y_c_front))

        # Through cornea
        M_cf = refraction_matrix(1.0, nc, eye.R_cornea, sph_c)
        v = M_cf(y_c_front) @ np.array([y_c_front, u_after_prism])
        y_c_in, u_c_in = v[0], v[1]
        y_c_back = y_c_in + u_c_in * (eye.cornea_thickness / nc)
        segs.append((0, y_c_in, eye.cornea_thickness, y_c_back))

        M_cb = refraction_matrix(nc, naq, np.inf, 0.0)
        v2 = M_cb(y_c_back) @ np.array([y_c_back, u_c_in])
        y_aq, u_aq = v2[0], v2[1]
        d_aq = eye.lens_position - eye.cornea_thickness
        y_lens_front = y_aq + u_aq * (d_aq / naq)
        segs.append((eye.cornea_thickness, y_aq, eye.lens_position, y_lens_front))

        M_lens = thin_lens_matrix_power(eye.lens_power, sph_l)
        v3 = M_lens(y_lens_front) @ np.array([y_lens_front, u_aq])
        y_l_out, u_l_out = v3[0], v3[1]
        d_vit = eye.axial_length - eye.lens_position
        y_ret = y_l_out + u_l_out * (d_vit / nvit)
        segs.append((eye.lens_position, y_l_out, eye.axial_length, y_ret))

        for (x1, y1, x2, y2) in segs:
            self.ax_main.plot([x1, x2], [y1, y2], color=col, alpha=alpha, lw=1.2)

    # --------------------------------------------------------------------------
    # HUD & Update
    # --------------------------------------------------------------------------
    def draw_hud(self):
        self.ax_info.clear()
        self.ax_info.axis('off')

        eye = self.eye
        vd1_m = self.lens1_distance / 1000.0
        vd2_m = self.lens2_distance / 1000.0
        F1 = self.lens1_power
        F2 = self.lens2_power

        # Vertex‑compensated powers (paraxial, useful even for progressive as an average)
        Fc1 = F1 / (1 - vd1_m * F1) if (F1 != 0 and (1 - vd1_m * F1) != 0) else 0.0
        Fc2 = F2 / (1 - vd2_m * F2) if (F2 != 0 and (1 - vd2_m * F2) != 0) else 0.0

        d_sep = abs(self.lens1_distance - self.lens2_distance) / 1000.0
        Feq = F1 + F2 - d_sep * F1 * F2
        Total_Fc = Fc1 + Fc2

        total_sys_power = eye.total_paraxial_power() + Total_Fc
        focus_dist = 1000.0 / total_sys_power if total_sys_power != 0 else np.inf

        if focus_dist < eye.axial_length - 0.4:
            f_stat, f_col = 'Myopic Shift (Focus before retina)', '#FF5252'
        elif focus_dist > eye.axial_length + 0.4:
            f_stat, f_col = 'Hyperopic Shift (Focus behind retina)', '#FFAB40'
        else:
            f_stat, f_col = 'Optimal Focus', '#00E676'

        blur_rad = self.compute_blur_radius()
        fov_half = self.compute_fov_half()

        # Progressive info
        prog_info = ""
        if self.lens1_progressive and self.lens1_add > 0:
            prog_info += f"Lens1 Progressive: Dist {F1:+.2f} D, Near {F1+self.lens1_add:+.2f} D (Add {self.lens1_add:+.2f})\n"
        if self.lens2_progressive and self.lens2_add > 0:
            prog_info += f"Lens2 Progressive: Dist {F2:+.2f} D, Near {F2+self.lens2_add:+.2f} D (Add {self.lens2_add:+.2f})\n"

        hud_text = f"""
EYE METRICS
━━━━━━━━━━━━━━━━━━━━━━━━
Condition:  {eye.condition.upper()}
Axial Len:  {eye.axial_length:.1f} mm

LENS 1 (PINK)
━━━━━━━━━━━━━━━━━━━━━━━━
Power:      {F1:+.2f} D  {'(Prog)' if self.lens1_progressive else ''}
Vertex (x): {self.lens1_distance:.1f} mm
Eff. Fc1:   {Fc1:+.2f} D

LENS 2 (BLUE)
━━━━━━━━━━━━━━━━━━━━━━━━
Power:      {F2:+.2f} D  {'(Prog)' if self.lens2_progressive else ''}
Vertex (x): {self.lens2_distance:.1f} mm
Eff. Fc2:   {Fc2:+.2f} D

COMBINED POWERS
━━━━━━━━━━━━━━━━━━━━━━━━
Equiv. Feq: {Feq:+.2f} D
Sum at Cornea: {Total_Fc:+.2f} D

{prog_info}
IMAGE QUALITY
━━━━━━━━━━━━━━━━━━━━━━━━
Blur radius: {blur_rad:.3f} mm
Field of View: ±{fov_half:.1f}°
"""
        self.ax_info.text(0.05, 0.95, hud_text, transform=self.ax_info.transAxes,
                          color='white', fontsize=11, va='top', fontfamily='monospace')
        self.ax_info.text(0.05, 0.22, f_stat, transform=self.ax_info.transAxes,
                          color=f_col, fontsize=14, fontweight='bold', va='top')
        controls = "[1/2/3] Eye | [C] Chrom | [P] Sphr | [Q] Quit | [Prog buttons] Progressive"
        self.ax_info.text(0.05, 0.05, controls, transform=self.ax_info.transAxes,
                          color='#888', fontsize=10, va='top')

    def update(self, val):
        self.lens1_distance = self.slider_vd1.val
        self.lens1_power = self.slider_lp1.val
        self.lens1_add = self.slider_add1.val
        self.lens2_distance = self.slider_vd2.val
        self.lens2_power = self.slider_lp2.val
        self.lens2_add = self.slider_add2.val

        max_lens_vd = max(self.lens1_distance, self.lens2_distance)
        self.visor_distance = max(self.slider_vis.val, max_lens_vd + 2)
        self.lens_diameter = self.slider_diam.val

        self.eye.set_axial_length(self.slider_axl.val)

        self.ax_main.clear()
        self.ax_main.set_xlim(-50, 40)
        self.ax_main.set_ylim(-30, 30)
        self.ax_main.set_aspect('equal')
        self.ax_main.grid(True, color='#222222', linestyle='--')
        self.ax_main.set_title("Dual‑Lens Helmet Optics with Progressive Lens Support", color='white', pad=20, fontsize=14)

        self.draw_eye()
        self.draw_visor_system()
        self.trace_rays()
        self.draw_hud()

        self.fig.canvas.draw_idle()

if __name__ == "__main__":
    sim = OpticalSimulator()
    plt.show()