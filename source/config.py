class ModelNames:
    #  Path to \mujoco_menagerie\bitcraze_crazyflie_2\scene.xml
    model_path: str = r"/home/alexey/Desktop/mujoco-drone-control-main/mujoco_menagerie/bitcraze_crazyflie_2/scene.xml"

    quat_sensor: str = "body_quat"
    gyro_sensor: str = "body_gyro"

    camera: str = "track"

    body_thrust: str = "body_thrust"
    mx: str = "x_moment"
    my: str = "y_moment"
    mz: str = "z_moment"

class PhysicsParams:
    mass: float = 0.027
    g: float = 9.81

    jx: float = 2.3951e-5
    jy: float = 2.3951e-5
    jz: float = 2.3951e-5

    gx: float = -0.00001
    gy: float = -0.00001
    gz: float = -0.00001