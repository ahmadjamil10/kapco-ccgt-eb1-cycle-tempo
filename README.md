# KAPCO Energy Block 1 — Cycle-Tempo Models

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25188748.svg)](https://doi.org/10.5281/zenodo.25188748)

Steady-state, zero-dimensional (0-D) thermodynamic models of **Energy Block 1** of the Kot Addu Power Company (KAPCO) combined cycle gas turbine (CCGT) power plant in Kot Addu, Punjab, Pakistan, built in [Cycle-Tempo](https://asimptote.com/cycle-tempo/cycle-tempo-licensing) (Asimptote).

The models were developed during my MS thesis at the U.S.-Pakistan Center for Advanced Studies in Energy, National University of Sciences and Technology (NUST), and were used for the energy and exergy analysis and the condenser cooling water optimization published in *Applied Energy* (2021).

**Model files:** archived on Zenodo with restricted access — <https://doi.org/10.5281/zenodo.25188748>
**This repository:** documentation and a Python script to read the model inputs without Cycle-Tempo.

---

## Contents

| File | Description |
|---|---|
| `README.md` | This file |
| `read_gui.py` | Lists every component and its input parameters from a Cycle-Tempo `.gui` file (no Cycle-Tempo needed) |
| `ZENODO_README.md` | Copy of the detailed README in the Zenodo record: every model file, all model inputs, the development history and the fuel proxy |
| `LICENSE` | MIT licence for the code in this repository |

---

## The plant

| Section | Configuration |
|---|---|
| Gas turbines | 2 × Siemens V94.2 |
| Heat recovery | 2 × dual-pressure HRSG without supplementary firing; only HP steam drives the steam turbine, LP steam heats the common feedwater tank |
| Steam turbine | 1 × Siemens steam turbine (HP + LP sections), 2×1 configuration |
| Heat rejection | Water-cooled surface condenser with recirculating cooling water and cooling towers |
| Fuel | Furnace oil (primary fuel), modelled as a natural gas proxy matched to its LHV (43,000 kJ/kg) |

## The models

| Model | Description |
|---|---|
| **Design Case** | Baseload performance at commissioning in 1998; reference case in the paper |
| **Case 1** | Degraded plant in 2018, high-performance period (02:00–08:00) |
| **Case 2** | Degraded plant in 2018, low-performance period (14:00–16:00) |
| **Case 3** | Degraded plant in 2018, transitioning period (10:00–12:00 and 18:00–24:00) |
| Off-design | Case 1 prepared for off-design calculation of the HRSG |

Cases 1–3 are built from 120 hours of real-time baseload operating data recorded in 2018. The Zenodo record also contains a natural gas variant of the Design Case, the fuel composition file and earlier development versions. Its detailed README, with all model inputs, is included here as [`ZENODO_README.md`](ZENODO_README.md).

---

## Getting the model files

1. Go to the Zenodo record: <https://doi.org/10.5281/zenodo.25188748>
2. Click **Request access** and state your name, affiliation and intended use.
3. Access is granted for academic, non-commercial research (CC BY-NC 4.0).

## Running the models

The models require **Cycle-Tempo**, which is proprietary software and not included:
- Licences (educational licence available): <https://asimptote.com/cycle-tempo/cycle-tempo-licensing>
- Free one-month desktop demo, or a free trial of Cycle-Tempo Online: <https://asimptote.com/cycle-tempo-online/>

Open a `.gui` file in Cycle-Tempo and run the calculation. The `.gui` files store inputs only; results are recalculated on every run.

## Reading model inputs without Cycle-Tempo

`read_gui.py` needs only Python 3 (standard library, no extra packages):

```bash
python read_gui.py EB1_2018_case1_18C.gui
python read_gui.py EB1_2018_case1_18C.gui > case1_inputs.txt
```

Example output:

```
[7] Compressor
    PIN      = 0.9995
    POUT     = 9.9
    TIN      = 18
    TOUT     = 329
    ETHAM    = 0.997
```

---

## Related publications

**Main publication**

Jamil A, Javed A, Wajid A, Zeb MO, Ali M, Khoja AH, Imran M. Multiparametric optimization for reduced condenser cooling water consumption in a degraded combined cycle gas turbine power plant from a water-energy nexus perspective. *Applied Energy* 2021;304:117764. <https://doi.org/10.1016/j.apenergy.2021.117764>

**Extension of the work**

Reshaeel M, Javed A, Jamil A, Ali M, Mahmood M, Waqas A. Multiparametric optimization of a reheated organic Rankine cycle for waste heat recovery based repowering of a degraded combined cycle gas turbine power plant. *Energy Conversion and Management* 2022;254:115237. <https://doi.org/10.1016/j.enconman.2022.115237>

**Conference paper and presentation**

Jamil A, Javed A. Modelling, simulation and advanced exergy analysis of the Kot Addu combined cycle power plant's Energy Block 1. Preprint, engrXiv, 2026. <https://doi.org/10.31224/9069> · Presentation: <https://doi.org/10.13140/RG.2.2.21863.62882/1>

**MS thesis**

Jamil A. Probabilistic Modelling, Advanced Exergy Analysis, and Cooling Water Optimization of a Combined Cycle Power Plant. MS thesis, USPCAS-E, NUST, Islamabad, 2021. <https://doi.org/10.13140/RG.2.2.28941.58081>

## How to cite

If you use these models, please cite the *Applied Energy* paper and the Zenodo record:

Jamil A. Cycle-Tempo models of Energy Block 1 of the Kot Addu Power Company (KAPCO) combined cycle gas turbine power plant, Pakistan (Version 1.0). Zenodo, 2026. <https://doi.org/10.5281/zenodo.25188748>

---

## Licence

- Code in this repository (`read_gui.py`): **MIT licence** (see `LICENSE`).
- Model files on Zenodo: **CC BY-NC 4.0**.

The models are based on operating data provided by Kot Addu Power Company Limited (KAPCO) and are shared for research purposes; they are not an official KAPCO publication. Cycle-Tempo is proprietary software of Asimptote.

## Author

**Ahmad Jamil** — [ORCID 0000-0002-2419-9451](https://orcid.org/0000-0002-2419-9451)
