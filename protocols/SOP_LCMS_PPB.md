# STANDARD OPERATING PROCEDURE (SOP)
## High-Throughput Plasma Protein Binding (PPB) by LC-MS/MS

**Document ID:** PPB-SOP-001  
**Version:** 1.0  
**Date:** October 2025  

---

### 1. Purpose
To define the analytical method for evaluating the plasma protein binding of drug candidates using Rapid Equilibrium Dialysis (RED) or similar filtration methods, quantified by LC-MS/MS. This method supports human and preclinical species characterization.

### 2. Scope
This protocol applies to the DMPK group for the analysis of small molecule drug candidates. The method is designed for high-throughput screening (50+ compounds per batch).

### 3. Materials & Reagents
- **Plasma:** Human, Rat, Mouse, Dog (K2EDTA or Heparin).
- **Device:** Rapid Equilibrium Dialysis (RED) inserts or Ultrafiltration plates.
- **LC-MS/MS:** Triple Quadrupole Mass Spectrometer (e.g., Sciex 6500+ or equivalent).
- **Columns:** HSA (Human Serum Albumin) affinity columns or C18 columns for bioanalysis.

### 4. Experimental Procedure
1.  **Spike Preparation:** Spike test compounds into plasma at 1-10 µM final concentration.
2.  **Incubation:** Incubate samples at 37°C with 5% CO2 for 4 hours (equilibrium dialysis).
3.  **Sample Processing:**
    - Transfer post-incubation plasma (Donor) and buffer (Receiver/Filtrate) to 96-well plates.
    - Precipitate proteins with cold Acetonitrile containing Internal Standard (IS).
    - Centrifuge at 3000 x g for 20 mins.
4.  **LC-MS/MS Analysis:**
    - Inject supernatant onto the LC-MS system.
    - Monitor MRM transitions for each compound.

### 5. Data Analysis & QC Criteria
- **Calculations:**
  $$ f_u = \frac{\text{Area(Receiver)}}{\text{Area(Donor)}} $$
  $$ \% \text{Bound} = (1 - f_u) \times 100 $$
- **Acceptance Criteria:**
  - **Recovery:** 80% - 120% (if stability controls included).
  - **Precision (CV):** < 10% for replicates.
  - **Replicates:** Minimum n=3 per compound.

### 6. Records
All experimental conditions, weighing logs, and instrument methods must be recorded in the Electronic Laboratory Notebook (ELN) using the provided templates.
