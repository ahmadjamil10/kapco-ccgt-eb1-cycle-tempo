# KAPCO Energy Block 1 — Cycle-Tempo Models

Steady-state, zero-dimensional (0-D) thermodynamic models of **Energy Block 1** of the Kot Addu Power Company (KAPCO) combined cycle gas turbine (CCGT) power plant in Kot Addu, Punjab, Pakistan, built in [Cycle-Tempo](https://asimptote.com/cycle-tempo/cycle-tempo-licensing) (Asimptote) during my MS thesis at NUST (2020–2021).

The models were used for the energy and exergy analysis and the condenser cooling water optimization published in *Applied Energy* (2021), see Section 6. They cover the plant's 1998 commissioning performance (**Design Case**) and its degraded performance in 2018 in three time-of-day cases (**Cases 1–3**), built from 120 hours of real-time baseload data recorded in 2018. This folder contains the final models, an off-design version, the fuel composition file, and the earlier development versions for transparency.

**Author:** Ahmad Jamil — [ORCID 0000-0002-2419-9451](https://orcid.org/0000-0002-2419-9451) · [GitHub repository](https://github.com/ahmadjamil10/kapco-ccgt-eb1-cycle-tempo)

---

## 1. File overview

### Final models (use these)

| File | Description |
|---|---|
| `EB1_1998_design-case.gui` | **Design Case** — plant performance at baseload during commissioning in 1998 (furnace oil proxy). Used as the reference in the paper |
| `EB1_1998_design-case_NG-variant.gui` | Variant of the Design Case with near-pure natural gas (92.5 % CH₄, 8.81 kg/s per GT). Not used in the paper |
| `EB1_2018_case1_18C.gui` | **Case 1** — high-performance case, 02:00–08:00 (18 °C compressor inlet temperature) |
| `EB1_2018_case2_31C.gui` | **Case 2** — low-performance case, 14:00–16:00 (31 °C) |
| `EB1_2018_case3_25.8C.gui` | **Case 3** — transitioning case, 10:00–12:00 and 18:00–24:00 (25.8 °C) |
| `EB1_2018_case3_25.8C.pld` | Part-load design data for Case 3 (text file: design volume flows, bleed pressures, heat exchanger UA values). Same base name as its `.gui` file |
| `EB1_2018_case1_18C_offdesign.gui` | Case 1 prepared for **off-design** calculation: design UA values and design mass flows added to four HRSG heat exchangers (see Section 4) |
| `EB1_fuel_FO-proxy.CMP` | Fuel composition: natural gas proxy for furnace oil (see Section 3) |

### Archive: development versions (do not use for analysis)

Earlier versions, kept to show how the model was developed. They are not the validated models used in the publications.

| File | Date | Components / pipes | What changed |
|---|---|---|---|
| `archive/2020-01_EB1_v1_first-draft.gui` | Jan 2020 | 48 / 65 | First version. Fuel is near-pure natural gas (92.1 % CH₄, 3.5 % N₂). GT turbines defined by inlet temperature (1000 °C) and isentropic efficiency (0.89). No compressor/ambient inputs. HP drums at ~48 bar. Detailed condenser model. |
| `archive/2020-01_EB1_v1b_HRSG-tweaks.gui` | Jan 2020 | 48 / 65 | Same as v1 with adjusted HRSG temperature differences and steam qualities in some pipes. |
| `archive/2020-12_EB1_v2_FO-proxy-fuel.gui` | Dec 2020 | 48 / 64 | Fuel switched to the furnace oil proxy (88.38 % CH₄, 7.23 % N₂). Condenser simplified to a fixed-area model. LP drums at 2.4–2.6 bar. GT exhaust temperatures specified (524 / 517 °C). |
| `archive/2020-12_EB1_v3_final-layout.gui` | Dec 2020 | 52 / 68 | Final model layout: inlet-air and fuel-supply boundaries added, compressor inputs added (20.9 °C, 9.7 bar), detailed condenser model restored (0.068 bar). The two GTs still have different turbine inlet temperatures (1020 / 1007 °C). **Direct parent of Case 1.** |

### Development history

```
v1 first draft (Jan 2020) ─► v1b HRSG tweaks
        │
        ▼
v2 FO-proxy fuel (Dec 2020)
        │
        ▼
v3 final layout (Dec 2020) ─► Case 1 (Jan 2021) ─► Case 2, Case 3 (Feb 2021)
                                   │
                                   └─► Case 1 off-design (Feb 2021)

Design Case (Jan 2021) ─► Design Case NG variant (Jan 2021)
   separate model of the 1998 commissioning data (47 apparatus, 63 pipes)
```

---

## 2. Plant configuration

| Section | Modelled as |
|---|---|
| Gas turbines | 2 × Siemens V94.2 (compressor, combustor, turbine, generator) |
| Heat recovery | 2 × dual-pressure HRSG without supplementary firing (HP: economizer, evaporator, drum, superheater; LP: drum, evaporator). Only HP steam drives the steam turbine; LP steam heats the common feedwater tank |
| Steam turbine | 1 × Siemens steam turbine (HP section + double-cylinder LP section), fed by both HRSGs in a 2×1 configuration |
| Heat rejection | Water-cooled surface condenser (16 032 tubes) with recirculating cooling water and cooling towers |

### Pipe and apparatus numbering

| Series | Circuit |
|---|---|
| 100 / 200 | Gas turbine exhaust circuit (GT 1 / GT 2) |
| 300 | Main steam flow |
| 400 | Cooling water circuit |
| 500 / 600 | LP steam circuits (HRSG 1 / HRSG 2) |
| 700 / 800 | HP steam circuits (HRSG 1 / HRSG 2) |

---

## 3. Fuel: furnace oil modelled with a natural gas proxy

Energy Block 1 can run on natural gas, furnace oil (FO) and high-speed diesel; FO is its primary fuel and the one modelled here. In Cycle-Tempo the fuel is modelled as a **natural gas proxy** whose composition approximates the lower heating value (LHV) of the furnace oil.

| | LHV |
|---|---|
| Furnace oil (plant) | 43 000 kJ/kg |
| Proxy — Design Case | 43 007.9 kJ/kg |
| Proxy — Case 1 | 43 010.1 kJ/kg |
| Proxy — Case 2 | 43 009.3 kJ/kg |
| Proxy — Case 3 | 43 009.5 kJ/kg |

Proxy composition (mol %), as in `EB1_fuel_FO-proxy.CMP` and the Design Case and Cases 1–3:

| CH₄ | C₂H₆ | C₃H₈ | C₄H₁₀ | C₅H₁₂ | C₆H₁₄ | CO₂ | N₂ | O₂ |
|---|---|---|---|---|---|---|---|---|
| 88.38 | 2.87 | 0.38 | 0.15 | 0.04 | 0.05 | 0.89 | 7.23 | 0.01 |

Because of this approximation, fuel-side results (combustion products, flue gas composition, fuel exergy) reflect the proxy rather than the actual furnace oil.

---

## 4. Differences between the final models

### Design Case vs. Cases 1–3

The **Design Case** reproduces the 1998 commissioning performance at baseload. It is a separate model (47 apparatus, 63 pipes) with its own layout details, e.g. HP drums at 60 bar. Key inputs:

| Parameter | Unit | Design Case |
|---|---|---|
| Fuel mass flow per GT | kg/s | 9.36 |
| Compressor pressure ratio | – | 10.0 |
| Compressor inlet / ambient air temperature | °C | 30 |
| Air mass flow per GT | kg/s | 460.96 |
| GT exhaust temperature | °C | 563.5 |
| LP steam flow | kg/s | 16.98 |
| LP ST inlet temperature | °C | 222.2 |
| Condenser pressure | bar | 0.090 |
| Condenser incoming steam quality | % | 88.57 |
| Cooling water flow / inlet temperature | kg/s / °C | 5650 / 28.5 |

### Cases 1–3

The three degraded cases split 120 h of baseload operating data recorded in 2018 (logged every 2 h) by time of day, following the 24-hour performance trend of the gas turbines:

| Case | Time window | Performance | Data points |
|---|---|---|---|
| Case 1 | 02:00–08:00 | High | 20 |
| Case 2 | 14:00–16:00 | Low | 10 |
| Case 3 | 10:00–12:00 and 18:00–24:00 | Transitioning | 30 |

The 2018 data are taken as representative of the plant's degraded state at the time of the study (2021).

All three share the same layout (52 apparatus, 68 pipes). Only operating conditions differ.

| Parameter | Unit | Case 1 | Case 2 | Case 3 |
|---|---|---|---|---|
| Compressor inlet temperature | °C | 18.0 | 31.0 | 25.8 |
| Compressor inlet pressure | bar | 0.9995 | 1.000 | 0.9998 |
| Compressor outlet pressure | bar | 9.9 | 9.1 | 9.5 |
| Compressor outlet temperature | °C | 329 | 345 | 339 |
| Inlet air H₂O content | mol % | 0.42 | 0.75 | 0.56 |
| Air mass flow per GT | kg/s | 460 | 450 | 460 |
| Combustor air factor λ | – | 3.28 | 3.15 | 3.28 |
| GT turbine inlet temperature | °C | 1050 | 1050 | 1050 |
| GT exhaust temperature | °C | 564 | 578 | 570 |
| LP drum pressure (HRSG 1 / 2) | bar | 3.5 / 3.6 | 3.2 / 3.3 | 3.5 / 3.6 |
| HP drum pressure (HRSG 1 / 2) | bar | 50.4 / 50.6 | 49.0 / 50.6 | 50.4 / 50.77 |
| HP economizer outlet (HRSG 1 / 2) | °C | 272 / 274 | 273 / 273 | 271 / 273 |
| HP superheater outlet (HRSG 1 / 2) | °C | 497 / 504 | 504 / 513 | 500 / 509 |
| Condenser pressure | bar | 0.068 | 0.074 | 0.074 |
| Cooling water inlet temperature | °C | 25.0 | 26.8 | 26.24 |
| Cooling water mass flow | kg/s | 6300 | 6380 | 6250 |

### Inputs common to Cases 1–3

| Parameter | Value |
|---|---|
| Fuel supply | 64 bar, 108 °C |
| Combustor pressure drop | 0.22 bar |
| GT turbine mechanical efficiency | 0.998 |
| GT generator efficiency | 0.985 |
| ST generator efficiency | 0.9859 |
| HP feedwater pump outlet pressure | 82.3 bar |
| Condenser tubes (number / ID / OD / pitch) | 16 032 / 22 mm / 23 mm / 50.2 mm |
| Condenser heat transfer area | 9 943.5 m² |

### Off-design model

`EB1_2018_case1_18C_offdesign.gui` is Case 1 with two changes, so that the HRSG can be recalculated away from its design point:

- four HRSG heat exchangers carry design values (UA, design mass flow, and the Cycle-Tempo part-load parameter ETHA = 0.8);
- two of them no longer have a fixed outlet temperature (274 °C and 497 °C in Case 1); it is calculated instead.

| Heat exchanger | UA (Cycle-Tempo input) | Design mass flow [kg/s] |
|---|---|---|
| HX 1 | 416.3 | 8.72 |
| HX 2 | 1588.8 | 54.75 |
| HX 3 | 1381.7 | 53.15 |
| HX 4 | 544.9 | 54.75 |

---

## 5. How to run the models

The `.gui` files are binary Cycle-Tempo model files and can only be **run** in Cycle-Tempo. The software is not included here.

**Model type:** each component is modelled as a single control volume with mass, energy and exergy balances; there is no spatial resolution within components and no time dependence.

### Getting Cycle-Tempo
- **Licences** (educational licence available): <https://asimptote.com/cycle-tempo/cycle-tempo-licensing>
- **Free options:** a one-month desktop demo, or a free trial of Cycle-Tempo Online: <https://asimptote.com/cycle-tempo-online/>

The models were created with the Cycle-Tempo desktop version available in 2020–2021.

### Running a case
1. Install Cycle-Tempo (Windows).
2. Open one of the final `.gui` files, e.g. `EB1_1998_design-case.gui` or `EB1_2018_case1_18C.gui`.
3. Run the calculation.
4. Results (system efficiencies, power output, energy balance, exergy losses, pipe data) appear in Cycle-Tempo's output tables.

Notes:
- The `.gui` files store **inputs only**. Results are recalculated each time a model is run, so no results are stored in these files.
- For Case 3, keep `EB1_2018_case3_25.8C.gui` and `EB1_2018_case3_25.8C.pld` together in the same folder with the same base name.
- All files were renamed for this archive (original names: `kapco7-...`) and have not been re-opened in Cycle-Tempo since.

### Reading inputs without Cycle-Tempo
The Python script `read_gui.py` in the companion GitHub repository lists every component and its input parameters directly from a `.gui` file:

```bash
python read_gui.py EB1_2018_case1_18C.gui
```

GitHub repository: <https://github.com/ahmadjamil10/kapco-ccgt-eb1-cycle-tempo>

---

## 6. Related publications

### Main publication (these models)

Jamil A, Javed A, Wajid A, Zeb MO, Ali M, Khoja AH, Imran M. **Multiparametric optimization for reduced condenser cooling water consumption in a degraded combined cycle gas turbine power plant from a water-energy nexus perspective.** *Applied Energy* 2021;304:117764.
<https://doi.org/10.1016/j.apenergy.2021.117764>

### Extension of the work

Reshaeel M, Javed A, Jamil A, Ali M, Mahmood M, Waqas A. **Multiparametric optimization of a reheated organic Rankine cycle for waste heat recovery based repowering of a degraded combined cycle gas turbine power plant.** *Energy Conversion and Management* 2022;254:115237.
<https://doi.org/10.1016/j.enconman.2022.115237>

### Conference paper and presentation

Jamil A, Javed A. **Modelling, simulation and advanced exergy analysis of the Kot Addu combined cycle power plant's Energy Block 1.** Preprint, Engineering Archive (engrXiv), 2026.
<https://doi.org/10.31224/9069>

Jamil A, Javed A. **Modelling, simulation and advanced exergy analysis of the Kot Addu combined cycle power plant's Energy Block 1.** Presentation slides, ResearchGate.
<https://doi.org/10.13140/RG.2.2.21863.62882/1>

### MS thesis

Jamil A. **Probabilistic Modelling, Advanced Exergy Analysis, and Cooling Water Optimization of a Combined Cycle Power Plant.** Master of Science thesis in Thermal Energy Engineering, U.S.-Pakistan Center for Advanced Studies in Energy, National University of Sciences and Technology (NUST), Islamabad, 20 May 2021.
<https://doi.org/10.13140/RG.2.2.28941.58081>

### How to cite

If you use these models, please cite the *Applied Energy* paper above and this record (see the citation box on this Zenodo page).

---

## 7. Licence and data use

The model files and this README are licensed under the **Creative Commons Attribution-NonCommercial 4.0 International licence (CC BY-NC 4.0)**: <https://creativecommons.org/licenses/by-nc/4.0/>. You may share and adapt them for non-commercial purposes, provided you give appropriate credit by citing the publications listed in Section 6. For commercial use, please contact the author.

The script `read_gui.py` in the GitHub repository is licensed separately under the MIT licence.

The models are based on operating data provided by Kot Addu Power Company Limited (KAPCO) for Energy Block 1 and are shared for research purposes. The data reflect the plant at the time of the study (design data from 1998 commissioning; operating data from 2018) and are not an official KAPCO publication. Cycle-Tempo is proprietary software of Asimptote and is not included.
