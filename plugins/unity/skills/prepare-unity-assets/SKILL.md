---
name: prepare-unity-assets
description: Prepare Unity-oriented texture and video assets using the bundled local scripts. Use when a user wants metallic-smoothness, RGBA, ORM, or particle texture conversion, or the preserved FFmpeg transcode command; do not use for live Unity editor changes.
---

# Prepare Unity Assets

These scripts are offline asset helpers. Inspect the requested input folder, naming
scheme, target files, and overwrite behavior before execution; do not infer Unity
import settings, material assignments, or a project path from the script names.

## Script library

| Need | Script | Scope and boundary |
|---|---|---|
| Pack metallic into R and smoothness into A | [Combine_Texture_Unity.py](scripts/textures/Combine_Texture_Unity.py) | Detects texture names in one folder; converts roughness to smoothness and creates PNG output beside the inputs. |
| Pack diffuse and alpha/opacity into RGBA PNG | [Combine_Texture_Alpha_Unity.py](scripts/textures/Combine_Texture_Alpha_Unity.py) | Matches source names heuristically and writes PNG output beside the inputs. |
| Repack a supplied image to an ORM-style RGBA PNG | [ORM_Convert.py](scripts/textures/ORM_Convert.py) | Opens a user-selected image and writes a sibling _orm.png. |
| Split _BC_E_M.png particle maps | [particel_image_split.py](scripts/textures/particel_image_split.py) | Generates sibling _color.png and _emission.png files. |
| Transcode a Unity video asset | [unity视频转码.txt](scripts/video/unity视频转码.txt) | Historical FFmpeg command; replace its literal input and output filenames before use. |

## Use

- Match the source naming convention and output location before running a batch
  script. Existing output files are not evidence that they match the current input.
- These helpers make or overwrite files outside the plugin. Require the user's
  explicit target directory before a destructive or batch operation.
- Keep the scripts as source material. If a project needs different channel
  packing, make that decision from the target shader/import requirements rather
  than treating the old filename heuristics as universal.
