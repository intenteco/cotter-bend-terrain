# Asset Upgrade & Publication Audit — `cotter-bend-terrain`

- **Local Path:** `<workspace>/eco-intent\cotter-bend-terrain`
- **Target GitHub Repository:** `https://github.com/intenteco/cotter-bend-terrain` (**NOT ON GITHUB**)
- **Asset Family:** `corridor_geomorphic`
- **Assigned Execution Batch:** **Wave 6 — Regional Corridor & Catchment Geomorphology**
- **Involves Human Beings (`selfhood.n3` / `agency.n3`):** `False`
- **Synth `0.0.41.22` `verify-outputs` Status:** `fail`
- **Active `webizen-website` References:** None wired yet

---

## 1. Current Container, Geometry & Binary State

| Deliverable / Check | Present / Value | Notes |
| :--- | :--- | :--- |
| **`.hmc` Container (`QBDL` v1)** | `1` file(s) | `cotter-bend-terrain.hmc` (`14.98 MiB`, `16` entries, valid=`True`) |
| **Streaming LODs (`dist/lods/*.10d`)** | `3` file(s) | Target: `lod0`, `lod1`, `lod2` (+ `rhizosphere` for flora) |
| **Compiled `.q42` Vaults** | `boundary.q42, cotter-bend-terrain-gtop.q42, index.q42` | Target: `index.q42` + `taxon.q42` |
| **Matter `.m64` / Field `.emf` / Audio `.qac`** | `m64=1`, `emf=1`, `qac=0` | Bidirectionally coupled physical & spectral sidecars |
| **VibeScript Recipe (`actuation.vibe`)** | `0` morphism calls (`0` distinct) | `actuation.vibe` present: `True` |
| **Git State** | `init=True`, `commits=0`, `dirty=8` | Remote: `UNSET` |

### Binary `.10d` Envelope Inspection

| `.10d` File | Header | Verts / Tris | Metric AABB (`min` -> `max` m) | Diag (m) | `HOLO` `0x0306` | `MSTR` `0x0304` | `CBLD` `0x0305` | `MAT4` / `UV01` / `SKL` |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| `cotter-bend-terrain-pbr.10d` | `v2` | `16379` / `7554` | `[-1650.0, -35.0, -1350.0]` -> `[2550.0, 222.78, 1194.0]` | `4917.1523` | `True` | `True` | `True` | `MAT=True, UV=True, SKL=SKL2, EONT=True` |
| `cotter-bend-terrain.10d` | `v2` | `16379` / `7554` | `[-1650.0, -35.0, -1350.0]` -> `[2550.0, 222.78, 1194.0]` | `4917.1523` | `True` | `True` | `True` | `MAT=True, UV=True, SKL=SKL2, EONT=True` |

---

## 2. Ontological, SHACL/N3 & W3C Solid Alignment Status

- **`manifest.q42.yaml` (`yaml-ld-q42` v2):** `True` | **`L0`–`L6` Strata:** `True` (`L6_QuantumPhysics`: `True`)
- **10D Coordinates:** `False` | **3 Delivery Profiles (`film`/`open_world_game`/`cartoon`):** `False` | **Component/Organ BOM:** `False`
- **N3Logic (`.n3`) Files:** `2` | **SHACL (`shapes.shacl.ttl`) Files:** `0` | **ShEx (`.shex`) Files:** `0` | **Legacy OWL Axioms Present:** `False`
- **QUDT Physical Units:** `False` | **Human-Being Grounding (`selfhood.n3` / `agency.n3`):** `False` | **W3C Solid Exit Metadata:** `False`
- **Google Colab High-RAM Ontology Burst Candidate (`synth colab`):** `True` *(strictly native QualiaDB/Synth runtime, `disallow_third_party_rdf_engines: true`)*

### Recommended External Ontology Bindings (`<workspace>/lod-cloud\lod-q42-ontology-index.jsonld`)
- **`bioportal-envo`** (*Environment Ontology*, tier `T1_DirectQ42Ready`, migrate OWL -> SHACL+N3)
- **`geonames-semantic-web`** (*GeoNames Semantic Web*, tier `T1_DirectQ42Ready`, direct RDF/N3/SHACL, **Colab High-RAM Burst**)
- **`artxscienceinternational-wikidata`** (*Wikidata entry for Art × Science International*, tier `T1_DirectQ42Ready`, direct RDF/N3/SHACL)
- **`dbpedia`** (*DBpedia*, tier `T1_DirectQ42Ready`, migrate OWL -> SHACL+N3, **Colab High-RAM Burst**)

---

## 2B. Semantic Spatial, Horizon & Boundary Description (`GTOP` `0x0300` + `RCC8` `.q42` + `.m64`)

- **Current `GTOP` (`0x0300` Geometry-Topology Complex) in `.10d`:** `False` | **Primary Terrain/Hydrology Substrate:** `True`
- **Role in Spatial Scripting:** Primary Landscape / Corridor / Hydrological Substrate Twin — serves as the authoritative spatial boundary & horizon provider queried by all placed flora (root IK), vehicles (traction/grade), buildings (footings), and fauna (navigation/wading).

### Required Structured Boundary, Horizon & Socket Contracts
- **Vertical Stratigraphic & Hydrodynamic Horizons (`.m64` `M64StrataColumnRecord` + `M64PhaseJunctureRecord`):** per Hilbert DGGS cell `h_terrain(x,z)` + surface normal/slope, `h_water(x,z)` + flow vector/flood stage, and 6-layer SLGA soil horizons (`O/A/B/C` -> `saprolite` -> `h_bedrock(x,z)` + `phreatic_water_table_m`) queried by tree `SKL2` root-skeleton clamping and Bekker-Wong/Mohr-Coulomb tire contact (`couple_continuum_xpbd`).
- **Horizontal Surface Regime & Corridor Zone Polygons (`GTOP` `0x0300` 2-cells + `synthesize_corridor_and_isogloss`):** typed semantic regions (`carriageway_lane`, `gravel_shoulder`, `drainage_swale`, `cut_fill_batter`, `footpath_trail`, `riparian_buffer`, `wading_ford_zone`, `civic_pad_clearing`, `conservation_exclusion_zone`).
- **Topological Seam Links & NavMesh Portals (`filter_gpu_vbd_contact_and_seam_links` + `navigate_funnel_orca`):** 1-cell curb/bank/waterline/fence boundary seams, accessible grade portals (`<= 1:14`), vehicle turnout laybys, and wildlife crossing corridors.
- **Situated Place-Time & Deontic Land-Care Predicates (`encode_spatial_predicates_and_situated_place_time` + `Rcc8ConfigurationShape`):** `RCC8` containment/adjacency (`NTPP`, `EC`, `PO`) + QUDT soil pH/moisture/bearing-capacity + SHACL excavation/clearing gates.

---

## 2C. Responsive `.q42` Environmental Logic, Online Botany Datasets, Variants & Foliage Architecture

- **Responsive Interaction Vault (`SLG-VM` `N3Logic` inside `.hmc`):** `dist/artefact.q42` (currently has `N3Logic` rules: `False`)
- **Multi-Variant `TwinFamilyManifest` (`variant_matrix.rs`) Present:** `False` | **`PROC` (`SectionType=18`) Procedural Seed Section:** `True`
- **Variant & Seeded Diversity Target:** Optional operational state / configuration variants via `IOVR` (`0x0302`) instance overrides (`new`, `weathered`, `deployed`, `stowed`).

### Declarative Cross-Entity & Responsive Environment Rules (`.q42` + `actuation.vibe`)
- **Soil Compaction, Wheel Rutting & Footpath Desire-Line Evolution (`.m64` + `N3Logic`):** Accumulate pedestrian/fauna/4WD pass impulses per Hilbert cell (`sim_soil_compaction`), depressing `h_terrain(x,z)` ruts in wet clay/loam and attenuating groundcover vigor along heavily trafficked tracks.
- **Hydrodynamic Wake, Fordability & Riparian Moisture Broadcast:** Couple wading/boat/vehicle water entry to `EulerianWavefieldRecord` Kelvin wakes and broadcast river stage + phreatic water-table shifts to adjacent riparian flora `taxon.q42` instances.

---

## 3. Rigging, Animation, Runtime Scripting, Triggers/Macros & Tiny-LLM (`p64`) Readiness

- **Current `.10d` Binary Sections:** `SKL1/SKL2=True` | `EONT (SectionType 17 Affordance Table)=True` | `MRP1 Morphs=False`
- **Current `source/actuation.vibe` State:** `stub_only` (`951 B`, canonical `on_tick`/`on_trigger`/`on_macro` hooks=`False`)
- **Required Rigging & Articulation:** Continuous field & hydrodynamic surface manifold (`HOLO` `0x0306` `EulerianWavefieldRecord` + `.m64` strata): river surface wavefield advection, riffle foam mask, water-level stage height offset, and cut-and-fill batter drainage.
- **Required Animation Clips / Blendspaces (`ABSM` / `NLA`):** `baseflow_riffle_advection`, `storm_runoff_stage_rise`, `wind_ripple_shear`

### Required Event Triggers (`IntentBus` / `DirectSpaceState` / Environmental)
- `trigger.catchment_rainfall_pulse (upstream inflow m3/s -> raise river stage & update wading/fordability hazard)`
- `trigger.vehicle_or_wader_water_entry (collider contact -> spawn ripple impulse & apply hydrodynamic drag/buoyancy)`

### Required Multi-Step Composable Macros (SHACL-Gated)
- `macro.flood_stage_progression: step hydrograph -> update `.m64` bank saturation -> trigger riparian tree hydraulic-lift response`

### Future Tiny-LLM (`.p64`) Preparation Contract *(Interface Prep Only — Model Weights Separate)*
- **EONT & AI Tool Projection:** Invoke `qualia.twin.evaluate_ethogram_and_entity_affordance` with `export_ai_tools: true` so every `AffordanceBinaryRecord` (`action_id`, preconditions, state deltas, `animation_clip_id`) exports a deterministic tool/macro descriptor.
- **Governed Token Decoding (`infer.decode.governed_token_step`):** Pin stable 64-bit `action_id` & `macro_id` symbols in `ontology/*.n3` so a future tiny `.p64` model (`infer.decode.governed_token_step`) selects only valid, grammar-constrained action/macro IDs — never raw joint floats.
- **Compact Observation Slot Summary:** Expose `summarize_observation(instance_state_64)` in `source/actuation.vibe` emitting <= 16 named semantic slots (< 128 tokens) for tiny-LLM context windows.
- **Closed-World SHACL + Deontic Firewall:** Gate every LLM-proposed trigger/macro through `shacl_credential_gate` + `deontic_govern` (`qualia-agency.shacl.ttl`) before `QualiaPortal` executes any `SKL2` motor or port mutation.

---

## 4. Required Updates Before Initial Release (`12` Items)

1. [ ] **[DOM-AX-1 Natural Geomorphic Twin]** Keep in `eco-intent` (`intenteco`) as natural catchment landform/river twin and configure `origin` remote.
2. [ ] **[Compile `dist/taxon.q42`]** Compile N3Logic + SHACL ontology into `dist/taxon.q42`.
3. [ ] **[Structured Semantic Spatial & Boundary Description (`GTOP` `0x0300` + `RCC8` `.q42`)]** Seal anchored `GTOP` geometry-topology graph (`qualia.topology.harbour_gtop_geometry_graphs`, currently `GTOP=False`) + `RCC8`/situated spatial predicates (`qualia.q42.encode_spatial_predicates_and_situated_place_time`) encoding footprints, horizon/enclosure boundaries, clearance zones, NavMesh portals, and 3D socket anchors for deterministic VibeScript/SHACL scripting.
4. [ ] **[Responsive Environmental & Cross-Entity Logic (`dist/artefact.q42` inside `.hmc`)]** Author zero-heap `N3Logic` (`SLG-VM`) interaction rules in `ontology/` -> `dist/artefact.q42` coupling `GTOP`/`RCC8` contact, `EONT` affordances, and `actuation.vibe` (e.g., walk-through grass parting, herbivore grazing morph + physiological regrowth, perching/browsing, weather/soil/microgrid feedback).
5. [ ] **[Runtime Scripting & Macros (`source/actuation.vibe`)]** Upgrade `actuation.vibe` (currently `stub_only`, `951 B`) to implement `on_spawn`, `on_tick`, `on_trigger`, `on_macro`, and `summarize_observation` driving `SKL2` clips `['baseflow_riffle_advection', 'storm_runoff_stage_rise', 'wind_ripple_shear']`.
6. [ ] **[Tiny-LLM (`.p64`) Readiness Contract]** Project `export_ai_tools: true` (`qualia.twin.evaluate_ethogram_and_entity_affordance`) + grammar-constrained `action_id`/`macro_id` lexicon and SHACL/deontic firewall hooks so a future tiny `.p64` model can safely trigger macros without re-authoring the asset.
7. [ ] **[10D Coordinates]** Add `coordinates_10d: [q, v, w, x, y, z, t, alpha, mu, sigma]` in `manifest.q42.yaml`.
8. [ ] **[Three Delivery Profiles (`FILM` / `GAME` / `TOON`)]** Declare distinct `film`, `open_world_game`, and `cartoon` delivery profiles in `manifest.q42.yaml` (`ID-04`).
9. [ ] **[Hierarchical Component/Organ BOM]** Populate `components:` (for `poiesis`) or `organs:`/`anatomical_parts:` (for `intenteco`) with distinct part DIDs (`REQ-MADE-001`).
10. [ ] **[Author SHACL Shapes (`shapes.shacl.ttl`)]** Add closed-world SHACL validation shapes (`ontology/shapes.shacl.ttl`) enforcing QUDT bounds, BOM/organ completeness, and deontic constraints.
11. [ ] **[QUDT Physical Quantities]** Annotate mass, dimensions, density, modulus, power, and flow rates with `http://qudt.org/schema/qudt/` units.
12. [ ] **[Create & Push GitHub Repo]** Create `https://github.com/intenteco/cotter-bend-terrain` and push clean `main` commit (currently `0` local commits, `8` uncommitted paths).

## 5. Desirable / High-Grade Enhancements (`2` Items)

1. [ ] **[W3C Solid Exit Strategy Metadata]** Add W3C Solid Pod export mappings (`solid:TypeIndex`, `acp:AccessControl`, lossless `.q42` <-> `.ttl`/`.nq` roundtrip provenance) aligned with `lod-cloud/solid_exit_exporter.py`.
2. [ ] **[193-Row Deliverable Dossier (`dossier/claims.json`)]** Populate/refresh pinned catalogue `2026-10-24.2` deliverable ledger (`model-completion-claims.md`).