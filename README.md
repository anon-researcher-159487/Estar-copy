# A Bayesian framework to spatially constrain habitat suitability maps from species distribution models

![alt text](docs/Castor_wall.jpg)

Estar implements the Bayesian framework from the paper "A Bayesian framework to spatially constrain habitat suitability maps from species distribution models" (authors: anonymous). It constrains habitat‑suitability maps by integrating occurrence data, sampling effort and reference ranges (Permanence of Ratios). The repo contains the Estar library (core algorithms) and a minimal runnable example under `example/`. 

Estar is a method designed for bayesian incorporation of various information sources to refine habitat suitability maps from species distribution models. 
Habitat suitability maps are often computed as an estimation of the potential range of the focal species, to approach instead the real occupied range that is usually smaller, 
ecologists need to apply a spatial restriction. The simplest method remains to 'clip' the habitat suitabilty map by a reference range, however it assumes independence between information provided
by the habitat suitability and the reference range conserning the presence of the species. Estar method permits to integrate these informations more rigorously using permanence of ratios.
This integration method permits to use  reference ranges and occurences alongside habitat suitability to improve performances when predicting species presence. Our work show important improvement
regarding True Skill Statistic (TSS) and Area Under the Curve (AUC) scores. See the following plot showing the improvement on TSS max (for the best threshold for binarisation of the continuous output) VS the simple clipping method
and habitat suitability without treatment. Green dots on the different maps represents ground truth locations with known presences (known absences are not plotted here). We used IUCN breeding range extents as reference ranges in this work.

Direct link to the notebook for quick example >>> [Notebook](example/notebook_example.ipynb)

![alt text](<docs/final comparison (1).png>)

Our work shows that when predicting the breeding ranges of European bird species, Estar method  outperformed the simpler clipping approach for approximately 75% of species. With the
most pronounced gains were observed among long-distance migratory species, likely due to the inherently noisy spatial occurrence patterns associated with migratory behavior, resulting in less informative habitat suitability maps.
Our work also permit to predict occupied locations outside reference range if enough data support it, allowing better predictions in the case where the reference range is incomplete or outdated.

Table of contents
- [A Bayesian framework to spatially constrain habitat suitability maps from species distribution models](#a-bayesian-framework-to-spatially-constrain-habitat-suitability-maps-from-species-distribution-models)
  - [Framework \& example](#framework--example)
  - [Quick install (cross-platform)](#quick-install-cross-platform)
  - [Quickstart (example)](#quickstart-example)
  - [Repo layout](#repo-layout)
  - [Update / reinstall](#update--reinstall)
  - [Reporting issues](#reporting-issues)

---

## Framework & example

Inputs → Core → Outputs

- Inputs: habitat‑suitability rasters, occurrence/observation rasters, sampling effort rasters, reference range maps.  
- Core: Bayesian integration combining environmental suitability and sampling/density evidence to produce constrained continuous suitability, binary maps and spatial‑extent diagnostics.  
- Outputs: continuous constrained rasters, binary thresholded rasters, spatial‑extent rasters and diagnostic plots.

Framework diagram (placeholder)  
![Framework](docs/fig_framework.png)  
Example inputs → outputs (placeholders)  
![Example input HS](<docs/input HS.png>)
![Example Input Reference range](<docs/input RefRange.png>)
![Example outputs](docs/castor_fiber_output_example.png)

- Example data live under `example/inputs/`; produced results are in `example/outputs/`.

---

## Quick install (cross-platform)

Recommended: create an isolated environment.

- Using conda (Linux / macOS / Windows):
  ```
  conda create -n estar python=3.10 -y
  conda activate estar
  conda install -c conda-forge numpy scipy rasterio matplotlib shapely fiona geopandas -y
  pip install -r requirements.txt
  pip install -e .
  ```

- Using plain Python venv:
  ```
  python -m venv .venv
  ```
  Activate:
  - macOS / Linux: `source .venv/bin/activate`
  - Windows PowerShell: `.\.venv\Scripts\Activate.ps1`
  - Windows CMD: `.\.venv\Scripts\activate.bat`

  Then:
  ```
  pip install -r requirements.txt
  pip install -e .
  ```

Tip: use conda for easier installation of geospatial dependencies, then use pip for the package.

---

## Quickstart (example)

1. Edit `example/config.yaml` (set `working_dir`, paths and parameters). Use `${working_dir}` for convenient relative paths.  
2. Run:
   ```
   python example/run_pipeline.py
   ```
3. Inspect outputs in `example/outputs/` (continuous, binary, plots, spatial_extent).

Minimal config example:
```yaml
working_dir: "/path/to/project"
hs_dir: "${working_dir}/inputs/HS"
obs_dir: "${working_dir}/inputs/Obs"
output_dir: "${working_dir}/outputs"
random_seed: 154784.58
```

---

## Repo layout

- `example/` — minimal pipeline, sample inputs/outputs, `config.yaml`, `run_pipeline.py`  
- `estar/` — core library: `binarisation_methods.py`, `spatial_methods.py`, `utils.py`, `validation_tools.py`  
- `requirements.txt` — runtime dependencies  
- `docs/` — (optional) figures and diagrams

---

## Update / reinstall

- For editable (development) install:
  ```
  pip install -e .
  ```
- To upgrade a non-editable install:
  ```
  pip install --upgrade .
  ```
- Check installed package version:
  ```
  python -c "import estar; print(estar.__version__)"
  ```

---

## Reporting issues

When opening an issue include:
- `example/config.yaml`
- a short description of the problem
- a minimal sample of input files to reproduce the issue

--- 
License / Contributing / Badges can be added when the manuscript and repo are finalized.