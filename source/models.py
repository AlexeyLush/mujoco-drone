from typing import List, Tuple

class Position:
    xyz: Tuple[float, float, float]
    yaw: float

class SMCGains:
    k: float
    eps: float
    kp: float
    kd: float
