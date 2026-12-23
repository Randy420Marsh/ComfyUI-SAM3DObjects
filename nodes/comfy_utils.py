"""Utility functions for SAM3DObjects nodes."""

import os
from pathlib import Path
import folder_paths

# Register model folder with ComfyUI's folder_paths system
_sam3d_models_dir = os.path.join(folder_paths.models_dir, "sam3dobjects")
os.makedirs(_sam3d_models_dir, exist_ok=True)
folder_paths.add_model_folder_path("sam3d", _sam3d_models_dir)


def get_sam3d_models_path() -> Path:
    """The SAM3D models directory: a "sam3dobjects" folder from extra_model_paths.yaml that holds the models,
    otherwise models/sam3dobjects inside ComfyUI (where missing files are downloaded to)."""
    models_dir = Path(folder_paths.models_dir) / "sam3dobjects"
    if not (models_dir / "ss_generator.safetensors").is_file():
        extra = list(folder_paths.folder_names_and_paths.get("sam3dobjects", ([],))[0])
        extra += [os.environ["SAM3DOBJECTS_MODELS"]] if os.environ.get("SAM3DOBJECTS_MODELS") else []      # see __init__.py
        for folder in map(Path, extra):
            if (folder / "ss_generator.safetensors").is_file():
                return folder
    models_dir.mkdir(parents=True, exist_ok=True)
    return models_dir


def refuse_download(files, folder) -> None:
    """Models are never downloaded by themselves: say what is missing and where it was looked for.
    SAM3D_DOWNLOAD=1 in the environment allows it (a first installation)."""
    if os.environ.get("SAM3D_DOWNLOAD") == "1":
        return
    searched = [str(Path(folder_paths.models_dir) / "sam3dobjects")]
    searched += folder_paths.folder_names_and_paths.get("sam3dobjects", ([],))[0]
    searched += [os.environ.get("SAM3DOBJECTS_MODELS", ""), str(folder)]
    raise FileNotFoundError(
        "SAM 3D Objects: missing or incomplete model files: {}. Searched in: {}. Put them there, or name their folder in "
        "extra_model_paths.yaml (sam3dobjects: ...). Nothing was downloaded.".format(
            ", ".join(sorted(files)), ", ".join(dict.fromkeys(x for x in searched if x))))
