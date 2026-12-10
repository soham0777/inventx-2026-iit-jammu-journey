import numpy as np
import matplotlib.pyplot as plt

# ----------------------------------
# INITIAL PARAMETERS
# ----------------------------------

vertex_distance = 12      # mm
f_lens = 100              # focal length
f_eye = 17                # eye focal length

y_rays = np.linspace(-10,10,15)

fig, ax = plt.subplots(figsize=(14,7))


# ----------------------------------
# DRAW FUNCTION
# ----------------------------------

def draw():

    ax.clear()

    global vertex_distance
    global f_lens

    x_lens=0

    x_eye=vertex_distance

    x_retina=x_eye+f_eye

    # Incoming Rays

    for y0 in y_rays:

        # Parallel Rays

        x1=np.linspace(-80,x_lens,100)

        y1=np.ones_like(x1)*y0

        ax.plot(
            x1,
            y1,
            color='gold'
        )


        # Refraction at lens

        angle1=-y0/f_lens

        x2=np.linspace(
            x_lens,
            x_eye,
            100
        )

        y2=y0+angle1*(x2-x_lens)

        ax.plot(
            x2,
            y2,
            color='gold'
        )


        # Eye refraction

        y_eye=y2[-1]

        angle2=-y_eye/f_eye

        x3=np.linspace(
            x_eye,
            x_retina,
            100
        )

        y3=y_eye+angle2*(x3-x_eye)

        ax.plot(
            x3,
            y3,
            color='gold'
        )



    # ----------------------------------
    # HELMET VISOR
    # ----------------------------------

    visor_x=-20

    ax.plot(
        [visor_x,visor_x],
        [-15,15],
        linewidth=6,
        alpha=0.3,
        color='gray'
    )

    ax.text(
        visor_x-5,
        16,
        "Helmet Visor"
    )



    # ----------------------------------
    # PRESCRIPTION LENS
    # ----------------------------------

    ax.plot(
        [x_lens,x_lens],
        [-12,12],
        linewidth=6,
        color='deepskyblue'
    )

    ax.text(
        x_lens-5,
        14,
        "Prescription Lens"
    )


    # ----------------------------------
    # EYE SHAPE
    # ----------------------------------

    eye_center_x=x_eye+10

    eye_radius=12

    theta=np.linspace(
        0,
        2*np.pi,
        400
    )

    eye_x=eye_center_x+eye_radius*np.cos(theta)

    eye_y=eye_radius*np.sin(theta)

    ax.plot(
        eye_x,
        eye_y,
        color='white'
    )



    # ----------------------------------
    # CORNEA
    # ----------------------------------

    theta=np.linspace(
        -np.pi/3,
        np.pi/3,
        100
    )

    cornea_x=(
        eye_center_x
        -eye_radius
        +2*np.cos(theta)
    )

    cornea_y=5*np.sin(theta)

    ax.plot(
        cornea_x,
        cornea_y,
        linewidth=2,
        color='cyan'
    )



    # ----------------------------------
    # RETINA
    # ----------------------------------

    theta=np.linspace(
        -np.pi/2,
        np.pi/2,
        200
    )

    retina_x=(
        eye_center_x
        +eye_radius*np.cos(theta)
    )

    retina_y=(
        eye_radius*np.sin(theta)
    )

    ax.plot(
        retina_x,
        retina_y,
        linewidth=4,
        color='magenta'
    )



    # ----------------------------------
    # VERTEX DISTANCE
    # ----------------------------------

    ax.annotate(
        '',
        xy=(x_lens, -18),
        xytext=(x_eye,-18),

        arrowprops=dict(
            arrowstyle='<->'
        )
    )


    ax.text(

        (x_lens+x_eye)/2,

        -22,

        f"Vertex Distance = {vertex_distance} mm",

        ha='center'

    )



    # ----------------------------------
    # INFO BOX
    # ----------------------------------

    ax.text(

        50,

        12,

        f"Lens Focal Length : {f_lens:.1f} mm",

        bbox=dict(
            facecolor='white',
            alpha=0.7
        )

    )



    ax.text(

        50,

        7,

        "A : VD -",

        bbox=dict(
            facecolor='white',
            alpha=0.7
        )

    )



    ax.text(

        50,

        3,

        "D : VD +",

        bbox=dict(
            facecolor='white',
            alpha=0.7
        )

    )



    ax.text(

        50,

        -1,

        "W : Lens Power +",

        bbox=dict(
            facecolor='white',
            alpha=0.7
        )

    )



    ax.text(

        50,

        -5,

        "S : Lens Power -",

        bbox=dict(
            facecolor='white',
            alpha=0.7
        )

    )



    ax.text(

        50,

        -10,

        "Q : Quit",

        bbox=dict(
            facecolor='white',
            alpha=0.7
        )

    )



    ax.set_title(

        "Integrated Optical Visor Simulator"

    )


    ax.set_xlim(-90,90)

    ax.set_ylim(-30,30)

    ax.grid(True)

    fig.canvas.draw_idle()



# ----------------------------------
# KEYBOARD CONTROLS
# ----------------------------------


def on_key(event):

    global vertex_distance

    global f_lens


    if event.key=='a':

        vertex_distance=max(

            1,

            vertex_distance-1

        )



    elif event.key=='d':

        vertex_distance+=1



    elif event.key=='w':

        f_lens=max(

            10,

            f_lens-5

        )



    elif event.key=='s':

        f_lens+=5



    elif event.key=='q':

        plt.close('all')

        return


    draw()



fig.canvas.mpl_connect(

    'key_press_event',

    on_key

)



draw()

plt.show()