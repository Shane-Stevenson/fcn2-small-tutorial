# Leveraging FourCastNetv2 with ECMWF `ai-models`

This tutorial shows how to run **global weather forecasts** with **FourCastNetv2** using ECMWF’s experimental **`ai-models`** CLI/API. It covers installation, CDS (ERA5) credentials, downloading required FourCastNetv2 assets (statistics + weights), running a forecast, and basic result visualization.

## What you’ll do

- Install ECMWF `ai-models` and the FourCastNetv2 plugin
- Configure a Climate Data Store (CDS) account + API key for ERA5 initialization data
- Download FourCastNetv2 “small” assets: `global_means.npy`, `global_stds.npy`, and `weights.tar`
- Run a 10-day forecast (output is a `.grib` file)
- Plot results with Python

---

## Prerequisites

- **Python 3.10+**
- **pip** (24.3.1+ works)
- **CDS account** (Climate Data Store)

You’ll also need to accept the ERA5 license in CDS before downloading.

---

## Setup

### 1) Create a working directory

```bash
mkdir fourCastNetv2
cd fourCastNetv2
```

### 2) Install ECMWF `ai-models` + FourCastNetv2 integration

```bash
pip install ai-models
pip install ai-models-fourcastnetv2
```

### 3) Install PyTorch

The tutorial uses:

```bash
pip install "torch==2.5.1"
```

> Note: GPU support depends on your CUDA/GPU generation; CPU-only runs are also possible (slower).

---

## Download FourCastNetv2 assets (small)

FourCastNetv2 needs two precomputed statistics files and the model weights. This repository has global_means.npy and global_stds.npy, you will need to download weights.tar

```bash
wget https://get.ecmwf.int/repository/test-data/ai-models/fourcastnetv2/small/global_means.npy
wget https://get.ecmwf.int/repository/test-data/ai-models/fourcastnetv2/small/global_stds.npy
wget https://get.ecmwf.int/repository/test-data/ai-models/fourcastnetv2/small/weights.tar
```

Make sure `global_means.npy` and `global_stds.npy` are in the directory where you run `ai-models` (or wherever your workflow expects them).

---

## Configure CDS credentials (ERA5 initialization data)

Install the CDS API client and create your CDS config file:

```bash
pip install "cdsapi>=0.7.4"
touch ~/.cdsapirc
```

Then add your personal URL and access token to `~/.cdsapirc`:

```yaml
url: https://cds.climate.copernicus.eu/api
key: <PERSONAL-ACCESS-TOKEN>
```
Instructions to do this can be found [here](https://cds.climate.copernicus.eu/how-to-api)

---

## Run a forecast

Example: run FourCastNetv2 “small” from ERA5 via CDS for **2023-01-10 00:00 UTC**:

```bash
ai-models --input cds --date 20230110 --time 0000 fourcastnetv2-small
```

By default, output is written to:

- `fourcastnetv2-small.grib`

You can set the output filename with `--path` (see `ai-models --help`).

---

## Work with the output GRIB

Forecasting produces a `.grib` file that you can inspect/plot in Python.

### Install plotting dependencies

```bash
pip install numpy xarray matplotlib cartopy
```

### Visualize

This repo includes `visualize.py` (or your own plotting script). A typical workflow is:

```bash
python visualize.py fourcastnetv2-small.grib
```

(Adjust arguments to match your script.)

---

## Troubleshooting

### “Weights only load failed” / `torch.load` errors (PyTorch 2.6+)
PyTorch 2.6 changed the default `torch.load` behavior (`weights_only=True`), which can break older checkpoints. Make sure you have the correct version of torch, 2.5.1

### Shape mismatch / wrong number of channels
If you try to run from a local GRIB (`ai-models --file ...`) and see mismatched channel counts, your input GRIB likely doesn’t contain the full set of fields expected by the model (e.g., 73 channels for `fourcastnetv2-small`). Combine all required GRIB parts (often multiple files) before running.

---

## References

See the accompanying tutorial slides for background and references.