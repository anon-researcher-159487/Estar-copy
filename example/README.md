

# Example Folder Structure for Estar Habitat Suitability Analysis

Template for running `run_pipeline.py` (wraps Estar's `runoverfile`). Includes sample data, `config.yaml`, and a simple pipeline.

## Current layout (example)
- config.yaml
- run_pipeline.py
- inputs/
  - HS/ (habitat suitability rasters)
  - Obs/ (observation rasters)
  - Reference range/ (IUCN/reference rasters)
  - Sampling effort/ (optional)
- outputs/
  - binary/
  - continuous/
  - plots/
  - spatial_extent/

## Quickstart
1. Place rasters under `inputs/` subfolders.
2. Edit `config.yaml` (set `working_dir`, tweak parameters). Use `${working_dir}` in paths.
3. Run:
   python run_pipeline.py

## Config parameters (short reference)
Use snake_case keys in `config.yaml`.

- working_dir (string) — base path used to build other paths.
- hs_dir, obs_dir, iucn_dir, sampling_effort_dir (string) — input directories.
- output_dir (string) — base output folder.
- random_seed (float) — RNG seed.
- obstaxa_file, subregion_file (string|null) — optional single-file inputs.
- ref_range_smooth (int) — smoothing distance.
- weight_env, weight_density (float 0.0-1.0) — algorithm weights.
- output_type (string) — e.g., "CR", "CR + Cut50".
- plot (bool) — generate plots.
- hs_treatment (string) — how to combine HS rasters.
- max_points (int) — max observation points.
- kde_mode (string) — KDE mode.
- output_name_patterns (list[string]) — filename patterns.


## Support
Report bugs with `config.yaml`, a short description, and a small sample of inputs.