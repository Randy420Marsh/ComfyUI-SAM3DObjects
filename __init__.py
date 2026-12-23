import logging
import sys

log = logging.getLogger("sam3dobjects")

log.info("loading...")

# The nodes run in a process of their own, which does not read extra_model_paths.yaml: tell it the folder through the environment.
import os
import folder_paths
for _folder in folder_paths.folder_names_and_paths.get("sam3dobjects", ([],))[0]:
    if os.path.isfile(os.path.join(_folder, "ss_generator.safetensors")):
        os.environ["SAM3DOBJECTS_MODELS"] = _folder
        break

from comfy_env import register_nodes
log.info("calling register_nodes")
NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS = register_nodes()

WEB_DIRECTORY = "./web"
__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS", "WEB_DIRECTORY"]
