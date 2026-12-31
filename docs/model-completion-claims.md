<!-- Copyright (c) 2026 Timothy Charles Holborn. Licensed under CC BY-NC-ND 4.0 -->
# Model Completion Claims — `cotter-bend-terrain`

- **Timestamp (UTC):** `2026-12-29T00:54:54.945039+00:00`
- **Maturity Tier:** `M1` (Track B `SOTA-11` verified binary upgrade; human art review pending)
- **Art Approval:** `"PENDING_HUMAN_REVIEW"` (never self-awarded)
- **License / Policy:** `CC-BY-NC-ND-4.0` / `PC-PAYDOWN-1.0`

## Artifact SHA-256 & Metrics
- **Primary Runtime `.10d`:** `dist/cotter-bend-terrain-pbr.10d` (`34d145333e196f2afab4e14016f3eadc6d63146cc9a35161bc71dae020cac23e`, `552768` B, `non_render_ratio=0.0`)
- **Sealed `.hmc` (`QBDL` v1):** `dist/cotter-bend-terrain.hmc` (`b0810f08a611713d3ac005cd3c721e75e51ea13ab33545194e8cbf96ff3f2e12`, `25128960` B, `ktx2_count=3`, `res=1024x1024`)
- **Geometry:** `16379` verts, `7554` tris, `dims=[4200.0, 257.78, 2544.0]`, `min_y=-35.0`
- **UV Coverage:** `u=[0.02, 0.98]`, `v=[0.02, 0.98]` (`96.0%` V)
- **Materials:** `1` (`MAT5` unit factor lock `base_color=[1,1,1,1]`, `roughness=1.0`, `TXVR 0x0412`)
- **Skeletal Rig:** `has_skl2=False`

## Delivery Targets (`REQ-ASSET-01`)
| Target | Path | Status | Evidence |
|---|---|---|---|
| **Open Master (Editable)** | `dist/open-master/cotter-bend-terrain-open-master.json` | Sealed | `master_10d` + source `.vibe` + `.qar` backup |
| **Film (`H5`)** | `dist/derivatives/cotter-bend-terrain-film-h5.10d` | Generated | `sha256=f5fa3f71a9cdd66e...` |
| **Open-World Game (`H4` slim)** | `dist/derivatives/cotter-bend-terrain-game-h4-slim.10d` | Generated | `sha256=34d145333e196f2a...` |
| **Cartoon (Stylized)** | `dist/derivatives/cotter-bend-terrain-cartoon.10d` | Generated | `sha256=80c986d544d2c52d...` |

## Honest Open IDs
- `HG-4`: Human visual art acceptance (`art_approval: "PENDING_HUMAN_REVIEW"`).
- Note: Procedural PBR texture synthesis / neural-v2 promotion completed; hero photogrammetry/sculpting polish remains open for human art-director sign-off.
