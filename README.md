# SeisSol_ParamStudies

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25758722.svg)](https://doi.org/10.5281/zenodo.25758722)
[![License](https://img.shields.io/badge/License-BSD%203--Clause-blue.svg)](https://opensource.org/licenses/BSD-3-Clause)

This is a bunch of generic scripts and templates 
that allows you to use SeisSol (https://github.com/SeisSol/SeisSol) for parameter studies. 
It was developed for DT-Geo (DTC-E4, Block 3) to generate 
a catalogue for AltoTiberina. It can be used as is for DT-Geo or easily be adapted for arbitrary problems.

# Requirements

## Python libraries

```bash
python -m pip install -r requirements.txt
```

## Run main.py
The setup currently uses SuperMUC-NG Phase1 (LRZ, Munich, Germany). 
Please refer to the manual or get in touch with us if you would like to use different hardware.
Otherwise just run 
```bash
cd Scripts && python3 main.py
```
to generate a 'Catalogue' directory with all input files and slurm scripts.

## SeisSol 

SeisSol needs to be available on the target machine (e.g., installed at ~/SeisSol). Make binaries available in 'Catalogue/seissol_bin/'

## Input Mesh and asagi_file

The input mesh and the asagi file are available via the Geo-INQUIRE Simulation Data Lake (SDL):
https://doi.org/10.82554/sdl-48 
Download them to 'Catalogue/mesh/' and 'Catalogue/asagi_file' respectively.

## Python packages needed on the HPC system
The postprocessing steps in the slurm jobs need additional Python packages on the HPC system.
```bash
# For using seissol_output_extractor
python -m pip install "seissolxdmfwriter>=0.3.0" seissolxdmf h5py mpi4py matplotlib "numpy<2" "scipy<1.14"
# For ComputeGroundMotionParametersFromSurfaceOutput_Hybrid.py
# make sure to load MPI module before installing mpi4py
git clone https://github.com/GEMScienceTools/gmpe-smtk ~/gmpe-smtk
cd ~/gmpe-smtk && git checkout 4f008173e89f6e4ba4450fb43e95ffdf51a7c2ba^
export PYTHONPATH=~/gmpe-smtk:$PYTHONPATH
```
See also the [GroundMotionParametersMaps Readme.md](https://github.com/SeisSol/SeisSol/tree/master/postprocessing/science/GroundMotionParametersMaps) and check
[SeisSol Readthedocs Firewall](https://seissol.readthedocs.io/en/latest/behind-firewall.html) for using pip and git behind SuperMUC's firewall.


# Submit Slurm jobs
For a last double check:
* Check whether the input directory is correct.
* Check your name/account, the project id and your email address.
* Make sure that the root output directory exists and is empty.
  
Then submit the generated slurm scripts with 'sbatch AltoTiberina*slurm'.

# Manual 

A Manual to adapt the workflow to *arbitrary parameter studies*
can be found in the README directory. It will also be useful to move the workflow to different hardware.

# License

Licensed under the BSD 3-Clause License, see LICENSE
