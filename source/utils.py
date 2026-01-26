import numpy as np
import mujoco.viewer

def wrap_to_pi(a: float) -> float:
    return (a + np.pi) % (2 * np.pi) - np.pi

def clip_ctrl(model: mujoco.MjModel, act_id: int, u: float) -> float:
    min_v, max_v = model.actuator_ctrlrange[act_id]
    return float(np.clip(u, min_v, max_v))