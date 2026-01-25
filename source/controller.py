import numpy as np
from source.config import ModelNames, PhysicsParams
from source.utils import wrap_to_pi
from source.models import Position, SMCGains
from typing import List



class SMCController:
    def __init__(self,
                 names: ModelNames,
                 physics: PhysicsParams,
                 waypoints: List[Position],
                 smc_xy: SMCGains,
                 smc_z: SMCGains,
                 smc_phi: SMCGains,
                 smc_theta: SMCGains,
                 smc_psi: SMCGains):

        self._names = names
        self._physics = physics

        self._waypoints = list(waypoints)

        self._smc_xy = smc_xy
        self._smc_z = smc_z
        self._smc_phi = smc_phi
        self._smc_theta = smc_theta
        self._smc_psi = smc_psi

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

        p_d, v_d, a_d = 0

        e_p = p_d - pos
        e_v = v_d - vel

        # SMC
        s_x = self._smc_xy.kd * e_v[0] + self._smc_xy.kp * e_p[0]
        s_y = self._smc_xy.kd * e_v[1] + self._smc_xy.kp * e_p[1]

        # virtual u
        ux = a_d[0] + self._smc_xy.kp * e_v[0] + self._smc_xy.k * sat(s_x, self._smc_xy.eps)
        uy = a_d[1] + self._smc_xy.kp * e_v[1] + self._smc_xy.k * sat(s_y, self._smc_xy.eps)

        ux = float(np.clip(ux, -self._limits.max_u_xy, self._limits.max_u_xy))
        uy = float(np.clip(uy, -self._limits.max_u_xy, self._limits.max_u_xy))

        return {}