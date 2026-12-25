---
title: "S452: Edition 26, SQL for ALL ICM InfoWorks Results for Nodes, Links and Subcatchments and SUDS, Runoff Surfaces and Land Use Input Parameters (LinkedIn, 2024)"
type: source
raw: raw/linkedin/2024-04-20-edition-26-sql-all-icm-infoworks-results-nodes-links-suds-dickinson-d7oae.md
kind: linkedin-article
author: Robert Dickinson
published: 2024-04-20
ingested: 2026-12-19
tags: [icm, sql, results, data-model, lid]
drafted_by: Robert Dickinson, with an opening summary and field lists that read as AI-written
reviewed: 2026-12-25
---
**What it is.** Edition 26 of Bob's LinkedIn newsletter: seven ICM SQL queries, each with its run dialog and grid, that put every result or input field of one object type in one grid. Four read results through TSR (links, nodes, subcatchments, 1D result points) and three read inputs (SUDS controls, runoff surfaces, land use). Raw file: [raw/linkedin/2024-04-20-edition-26-sql-all-icm-infoworks-results-nodes-links-suds-dickinson-d7oae.md](../../raw/linkedin/2024-04-20-edition-26-sql-all-icm-infoworks-results-nodes-links-suds-dickinson-d7oae.md). The screenshots, and so the SQL text itself, are not in the export.

**How it was written.** By Bob. The opening summary and the numbered field lists read as AI-written (they describe "the given SQL query"); the article does not say. The field names are copied as printed.

**Claims worth keeping**
- Link results through TSR in an ICM InfoWorks network: `oid`, `us_depth`, `us_flow`, `us_froude`, `us_vel`, `ds_depth`, `ds_flow`, `ds_froude`, `ds_vel`.
- Node results: `depth`, `flooding`, `flow_volume_difference`, `head`, `head_class`, `invert_elevation`, `lateral_inflow`, `max_depth`, `max_head`, `max_total_inflow`, `pressure`, `timesteps`, `total_flood_time`, `total_flood_volume`, `total_inflow`, `total_inflow_volume`, `volume`. The query takes the MAX, AVG and MIN of each, grouped and ordered by `oid`.
- Subcatchment results: 31 entries, among them `effrain`, `EVAPRATE`, `lid_drain`, `q_lid_in`, `q_lid_out`, `qbase`, `qcatch`, `qfoul`, `qinfsoil`, `qsurf01` to `qsurf12`, `qtrade`, `RAINFALL`, `runoff`, each with a `max_` form, and the time fields `sim_start`, `sim_end`, `timestep_no`, `timestep_start`, `timestep_duration`.
- SUDS controls: 35 entries named by layer prefix (`surf_`, `pave_`, `soil_`, `storage_`, `drainagemat_`, `underdrain_`) with `controL_id` (so printed), `soil_class` and `user_number_1` to `user_number_10`.
- Runoff surfaces: 50 entries, among them the Horton and Green-Ampt fields (`initial_infiltration`, `limiting_infiltration`, `decay_factor`, `average_capillary_suction`, `saturated_hydraulic_conductivity`, `initial_moisture_deficit`), `depression_loss`, `ground_slope`, `runoff_routing_type`, `runoff_volume_type` and `surface_type`. That query takes only the MAX of each.
- Land use is "the bridge between the Subcatchment Grid and the Runoff Surfaces": `land_use_id`, `p_area_1` to `p_area_12`, `runoff_index_1` to `runoff_index_12`, `population_density`, `wastewater_profile`, selected without aggregation.

**Checked at ingest.** The closing note says the next goal is "133 or 17*19"; 17 × 19 = 323, and 133 = 7 × 19 (Q149). The captions under the runoff surface and land use grids repeat "SQL Run Dialog for SUDS Controls", the caption of the SUDS grid.

**Feeds:** [ICM network tables and result fields](../concepts/icm-tables-and-result-fields.md), [ICM Link Results SQL (app)](../entities/icm-link-results-sql.md).
