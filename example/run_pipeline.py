import os
import yaml
from estar import rd, runoverfile
from pathlib import Path

try:
    BASE = Path(__file__).resolve().parent
except NameError:
    # __file__ not defined (interactive session); fallback to current working dir
    BASE = Path.cwd()

def load_config(path=None):
    path = path or os.path.join(BASE, "config.yaml")
    with open(path, "r") as f:
        return yaml.safe_load(f)

def resolve(p, working_dir):
    if p is None:
        return None
    p = p.replace("${working_dir}", working_dir) if isinstance(p, str) else p
    return os.path.normpath(p if os.path.isabs(p) else os.path.join(working_dir, p))

def ensure(path):
    if path is None:
        return
    os.makedirs(path, exist_ok=True)

def main():
    cfg = load_config()
    working_dir = cfg.get("working_dir") or os.getcwd()

    hs_dir = resolve(cfg.get("hs_dir"), working_dir)
    obs_dir = resolve(cfg.get("obs_dir"), working_dir)
    iucn_dir = resolve(cfg.get("iucn_dir"), working_dir)
    sampling_effort_dir = resolve(cfg.get("sampling_effort_dir"), working_dir)
    output_dir = resolve(cfg.get("output_dir"), working_dir) or os.path.join(working_dir, "outputs")
    plots_dir = os.path.join(output_dir, "plots")

    # basic existence checks for required inputs
    if not (hs_dir and os.path.isdir(hs_dir)):
        raise FileNotFoundError(f"hs_dir not found: {hs_dir}")
    if not (obs_dir and os.path.isdir(obs_dir)):
        raise FileNotFoundError(f"obs_dir not found: {obs_dir}")

    # create outputs
    ensure(output_dir)
    ensure(os.path.join(output_dir, "binary"))
    ensure(os.path.join(output_dir, "continuous"))
    ensure(plots_dir)
    ensure(os.path.join(output_dir, "spatial_extent"))

    # seed and simple validation
    rd.seed(cfg.get("random_seed", 154784.58))
    weight_env = cfg.get("weight_env", 0.5)
    weight_density = cfg.get("weight_density", 0.5)
    if not (0.0 <= weight_env <= 1.0 and 0.0 <= weight_density <= 1.0):
        raise ValueError("weight_env and weight_density must be between 0.0 and 1.0")

    # run pipeline
    runoverfile(
        hsfolder=hs_dir,
        obsfolder=obs_dir,
        obstaxafile=cfg.get("obstaxa_file"),
        subregionfile=cfg.get("subregion_file"),
        savefigfolder=plots_dir,
        RefRangeDistSmooth=cfg.get("ref_range_smooth", 50),
        WE=weight_env,
        Wdens=weight_density,
        typerange=iucn_dir,
        outputtype=cfg.get("output_type", "CR + Cut50"),
        plot=cfg.get("plot", False),
        HStreatment=cfg.get("hs_treatment", "nanmax"),
        maxpoints=cfg.get("max_points", 5000),
        KDE_mode=cfg.get("kde_mode", "network KDE"),
        listnamesformat=cfg.get("output_name_patterns")
    )

if __name__ == "__main__":
    main()