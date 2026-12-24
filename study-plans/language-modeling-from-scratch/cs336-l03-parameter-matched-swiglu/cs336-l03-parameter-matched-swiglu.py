import torch
import math

def silu(z: torch.Tensor) -> torch.Tensor:
    return z / (1 + torch.exp(-z))


def parameter_matched_swiglu(
    x: torch.Tensor, w_g: torch.Tensor, w_v: torch.Tensor,
    w_o: torch.Tensor, base_params: int,
) -> dict:
    """
    Returns output, hidden_width, and parameter_count in a dictionary.
    """
    H = w_g.shape[-1]
    d = x.shape[-1]
    h = min(H, max(1, math.floor(base_params / (3 * d) + 0.5)))

    # Calculs en float32
    x32 = x.float()
    g = x32 @ w_g[:, :h].float()
    v = x32 @ w_v[:, :h].float()
    output = (silu(g) * v) @ w_o[:h, :].float()

    return {
        "output": output.to(x.dtype),  # retour au type d'origine
        "hidden_width": h,
        "parameter_count": 3 * d * h,
    }