---
title: "S451: Using Ruby in InfoWorks ICM to create Network Statistics for QA/QC of Imported Model Data (LinkedIn, 2023)"
type: source
raw: raw/linkedin/2023-04-08-using-ruby-infoworks-icm-create-network-statistics-qaqc-dickinson.md
kind: linkedin-article
author: Robert Dickinson
published: 2023-04-08
ingested: 2026-12-19
tags: [icm, ruby, data-model, conversion, qaqc]
drafted_by: Robert Dickinson, with code explanations that read as AI-written
reviewed: 2026-12-25
---
**What it is.** A LinkedIn article, blog number "Ruby 1729/1/2", that walks through a Ruby script for an ICM SWMM network: it counts nodes, conduits and subcatchments and prints the totals and averages of their fields, as a check on data imported into ICM. The code is published in the ICM-SWMM-Tools-and-Examples/ICM-SWMM-Ruby repository, folder "0064 - ICM SWMM Network Overview". Raw file: [raw/linkedin/2023-04-08-using-ruby-infoworks-icm-create-network-statistics-qaqc-dickinson.md](../../raw/linkedin/2023-04-08-using-ruby-infoworks-icm-create-network-statistics-qaqc-dickinson.md). The output screenshot is not in the export.

**How it was written.** By Bob. The paragraphs that explain each code block ("The code snippet retrieves ...") read as AI-written; the article does not say. Claims that rest on them are flagged below.

**Claims worth keeping**
- The Ruby scripts are used to import and test SWMM5, InfoSewer, InfoSWMM and XPSWMM models into ICM, as either an SWMM or an InfoWorks network.
- The script takes the current network with `WSApplication.current_network` and the row object collections `_nodes`, `_links` and `_subcatchments`, and stops with an error if any is missing.
- An ICM SWMM network keeps its objects in `sw_node`, `sw_conduit` and `sw_subcatchment`. The InfoWorks network's node table is `hw_node`, "where hw stands for Hydroworks, the grandfather of ICM".
- "Hydroworks, IWCS, and ICM have been sold and developed by Wallingford/Innvyze/Autodesk since the late 1980s" (the article's spelling).
- Fields the script reads from `sw_conduit` include `length`, `Conduit_height`, `Conduit_width`, `Mannings_N`, `us_invert`, `ds_invert`, `number_of_barrels`, `us_headloss_coeff`, `ds_headloss_coeff`, `bottom_mannings_N`, `roughness_depth_threshold`, `initial_flow`, `max_flow`, `av_headloss_coeff`, `seepage_rate`, `flap_gate` and `culvert_code`.
- Fields it reads from `sw_subcatchment` include `area`, `percent_impervious`, `catchment_slope`, `width`, the Horton fields (`initial_infiltration`, `limiting_infiltration`, `decay_factor`, `max_infiltration_volume`), the Green-Ampt fields (`average_capillary_suction`, `saturated_hydraulic_conductivity`, `initial_moisture_deficit`), `curve_number`, `drying_time`, `time_of_concentration`, `hydraulic_length`, `shape_factor` and `initial_abstraction`.
- The node statistics cover invert, ground, full depth, initial depth, surcharge depth, ponded area, unit hydrograph area and flooding discharge coefficient, with counts of junctions, storage units and outfalls (AI-written passage, not checked against the code: the node loop is not printed).
- The hash tables come from github.com/chaitanyalakeshri/ruby_scripts, credited "to speed up the Ruby Network processing".

**Checked at ingest.** The code as printed in the article would not run (Q147). The lines, as they are in the raw file:
- `total_flooding_discharge_coeff = 0.0k` (a stray `k`).
- `average_invert = total_invert / number_node`; every other average divides by `number_nodes`.
- `printf "%-40s %-.3f\n", "Average Flooding Discharge Coeff", average_flooding_discharge_coeffs`; the variable set two blocks up is `average_flooding_discharge_coeff`.
- `links_hash_map = {` opens a brace that closes after `total_culvert_code = 0}`, and the subcatchment block does the same; `links_ro.each do |link` lacks its closing `|`.
- `total_flap_gate ||= link.flap_gate` assigns only when the total is nil or false; it starts at 0, which Ruby treats as true, so the "Average Flap Gate" printed is 0 whatever the network holds. `total_culvert_code ||= link.culvert_code` is the same.
- The text names the SWMM node table `sq_node`; the code reads `sw_node`.
The copy on GitHub was not checked.

**Feeds:** [ICM network tables and result fields](../concepts/icm-tables-and-result-fields.md), [Checking a SWMM5 model's conversion into ICM](../concepts/swmm5-to-icm-conversion-checks.md), [ICM Ruby: UI scripts and Exchange scripts](../concepts/icm-ruby-ui-and-exchange.md).
