# Copilot Instructions for Estar

## Project Overview
Estar implements a Bayesian framework to spatially constrain habitat suitability maps from species distribution models. It integrates occurrence data, sampling effort, and reference ranges to produce constrained habitat suitability outputs. The codebase consists of a core library (`estar/`), example pipeline (`example/`), and build/distribution files.

## Key Components
- **Core Library (`estar/` and `build/lib/estar/`)**: Contains main algorithms for binarisation, spatial methods, declustering, and validation. Entry points include `binarisation_methods.py`, `spatial_methods.py`, and `validation_tools.py`.
- **Example Pipeline (`example/`)**: Provides a runnable example with sample data, config, and a pipeline script (`run_pipeline.py`).
- **Configuration**: Uses `config.yaml` for pipeline parameters. Paths are often relative to `working_dir`.
- **Inputs/Outputs**: Inputs (rasters) are organized under `example/inputs/`; outputs are written to `example/outputs/` with subfolders for binary, continuous, plots, and spatial extent results.

## Developer Workflows
- **Install**: Use conda or venv. See root `README.md` for full instructions. Always install in editable mode: `pip install -e .`
- **Run Example**: From `example/`, run `python run_pipeline.py` after editing `config.yaml`.
- **Update/Build**: Use `setup.py` for packaging. No custom build scripts.
- **Testing**: No formal test suite; validate changes by running the example pipeline and inspecting outputs.

## Project Conventions
- **Snake_case** for config keys and most variables.
- **Relative paths** in config, using `${working_dir}` for portability.
- **Minimal dependencies**: All required packages are listed in `requirements.txt` and `README.md` install steps.
- **No custom CLI**: All entry points are Python scripts or library functions.

## Integration & Extensibility
- **Add new algorithms**: Place in `estar/` and expose via `__init__.py` if needed.
- **Pipeline customization**: Modify `example/run_pipeline.py` and `config.yaml`.
- **External data**: Place new rasters in the appropriate `example/inputs/` subfolder and update config.

## References
- Main documentation: `README.md` (root and `example/`)
- Example config: `example/config.yaml`
- Example pipeline: `example/run_pipeline.py`
- Core library: `estar/`

---
For questions or unclear conventions, review the `README.md` files or open an issue with a minimal reproducible example.
