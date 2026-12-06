"""DINOv2 feature extraction, adapted from the research notebook without changing its math."""
from __future__ import annotations
from typing import Any, Tuple
import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image, ImageOps

MODEL_NAME = "dinov2_vitb14"
IMG_SIZE = 224
IMAGENET_MEAN = torch.tensor([0.485, 0.456, 0.406]).view(1, 3, 1, 1)
IMAGENET_STD = torch.tensor([0.229, 0.224, 0.225]).view(1, 3, 1, 1)

def get_device() -> torch.device:
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")

def load_dinov2_model() -> Tuple[Any, torch.device]:
    """Load the same pretrained DINOv2 ViT-B/14 model used by the notebook."""
    device = get_device()
    model = torch.hub.load("facebookresearch/dinov2", MODEL_NAME, trust_repo=True)
    model = model.to(device).eval()
    return model, device

def preprocess_pil_for_dino(image: Image.Image) -> torch.Tensor:
    """Apply the notebook's 224x224 padding and ImageNet normalization."""
    image = ImageOps.exif_transpose(image).convert("RGB")
    image = ImageOps.pad(image, (IMG_SIZE, IMG_SIZE), method=Image.Resampling.LANCZOS, color=(245, 245, 245), centering=(0.5, 0.5))
    arr = np.asarray(image, dtype=np.float32) / 255.0
    tensor = torch.from_numpy(arr).permute(2, 0, 1)
    return (tensor - IMAGENET_MEAN[0]) / IMAGENET_STD[0]

def embed_query_image(image: Image.Image, model: Any, device: torch.device) -> Tuple[np.ndarray, np.ndarray]:
    """Return normalized global and 4x4 pooled local DINOv2 vectors."""
    batch = preprocess_pil_for_dino(image).unsqueeze(0).to(device)
    with torch.inference_mode():
        output = model.forward_features(batch)
        global_vector = F.normalize(output["x_norm_clstoken"], dim=-1)
        patches = output["x_norm_patchtokens"]
        batch_size, patch_count, dimension = patches.shape
        side = int(np.sqrt(patch_count))
        if side * side != patch_count:
            raise RuntimeError(f"Unexpected DINOv2 patch count: {patch_count}")
        patch_map = patches.transpose(1, 2).reshape(batch_size, dimension, side, side)
        local_map = F.adaptive_avg_pool2d(patch_map, (4, 4))
        local_vectors = F.normalize(local_map.flatten(2).transpose(1, 2), dim=-1)
    return (global_vector[0].cpu().numpy().astype(np.float32), local_vectors[0].cpu().numpy().astype(np.float32))
