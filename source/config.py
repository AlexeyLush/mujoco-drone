model_path= r"/home/alexey/Desktop/mujoco-drone-control-main/mujoco_menagerie/bitcraze_crazyflie_2/scene.xml"
quat_sensor = "body_quat"
gyro_sensor = "body_gyro"
camera = "track"
body_thrust = "body_thrust"
mx = "x_moment"
my = "y_moment"
mz = "z_moment"

class PhysicsParams:
    mass: float = 0.027
    g: float = 9.81

    jx: float = 2.3951e-5
    jy: float = 2.3951e-5
    jz: float = 2.3951e-5

    gx: float = -0.00001
    gy: float = -0.00001
    gz: float = -0.00001