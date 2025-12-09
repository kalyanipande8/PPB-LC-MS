import csv
import random
import os

def generate_mock_data(n_compounds=52, n_replicates=3, output_path="data/raw_lcms_data.csv"):
    """
    Generates synthetic LC-MS data for Plasma Protein Binding (PPB) assay.
    Uses standard libraries to avoid dependencies.
    """
    random.seed(42)

    compounds = [f"DRUG-{str(i).zfill(3)}" for i in range(1, n_compounds + 1)]
    
    # Headers
    data = [["Compound_ID", "Replicate", "Sample_Type", "Peak_Area"]]

    for drug in compounds:
        # Simulate true biological properties
        true_fraction_unbound = random.uniform(0.01, 0.99)
        true_total_area = random.gauss(1e6, 1e5)
        
        # Simulate experimental variability
        is_bad_run = random.random() > 0.90
        cv_noise = 0.15 if is_bad_run else 0.04

        for rep in range(1, n_replicates + 1):
            # Total Plasma
            total_area = random.gauss(true_total_area, true_total_area * cv_noise)
            
            # Filtrate
            true_filtrate_area = true_total_area * true_fraction_unbound
            filtrate_area = random.gauss(true_filtrate_area, true_filtrate_area * cv_noise)
            
            total_area = max(total_area, 0)
            filtrate_area = max(filtrate_area, 0)

            data.append([drug, rep, "Total_Plasma", int(total_area)])
            data.append([drug, rep, "Filtrate", int(filtrate_area)])

    # Save to CSV
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(data)
        
    print(f"Generated data for {n_compounds} compounds with {n_replicates} replicates at {output_path}")

if __name__ == "__main__":
    generate_mock_data()
