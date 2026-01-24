import numpy as np
from source.config import ModelNames, PhysicsParams


class SMCController:
    def __init__(self, names: ModelNames, physics: PhysicsParams):
        self._names = names
        self._physics = physics

    def __get_actuators(self):
        return 0

    def compute(self,data) -> dict:

        x, y, z = data.qpos[0:3]
        v_x, v_y, v_z = data.qvel[0:3]

        pos = np.array([x, y, z], dtype=float)
        vel = np.array([v_x, v_y, v_z], dtype=float)

        pos_ref = 0
        yaw_ref = 0

        if np.linalg.norm(pos_ref - pos) < 0.08 and \
                np.linalg.norm(vel) < 0.15 and \
                abs(wrap_to_pi(yaw_ref - psi)) < 0.2:
            self._pos_idx = (self._pos_idx + 1) % len(self._waypoints)



        return {}

    def wrap_to_pi(self, a: float) -> float:
        return (a + np.pi) % (2 * np.pi) - np.pi