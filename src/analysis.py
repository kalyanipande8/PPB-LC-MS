import csv
import statistics
import os

def calculate_cv(data_list):
    """Calculates Coefficient of Variation (%)"""
    if len(data_list) < 2:
        return 0.0
    mean_val = statistics.mean(data_list)
    if mean_val == 0:
        return 0.0
    stdev_val = statistics.stdev(data_list)
    return (stdev_val / mean_val) * 100

def check_qc(cv_total, cv_filtrate, cv_threshold=10.0):
    qc_notes = []
    status = "PASS"

    if cv_total > cv_threshold:
        qc_notes.append(f"High CV Total ({cv_total:.1f}%)")
        status = "FAIL"
    
    if cv_filtrate > cv_threshold:
        qc_notes.append(f"High CV Filtrate ({cv_filtrate:.1f}%)")
        status = "FAIL"
        
    return status, "; ".join(qc_notes)

def analyze_ppb_data(input_csv):
    """
    Processes raw LC-MS data to calculate PPB parameters.
    """
    # Read CSV
    with open(input_csv, 'r') as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Group by Compound
    compounds = {}
    for row in rows:
        c_id = row['Compound_ID']
        s_type = row['Sample_Type']
        area = float(row['Peak_Area'])
        
        if c_id not in compounds:
            compounds[c_id] = {'Total_Plasma': [], 'Filtrate': []}
        
        compounds[c_id][s_type].append(area)

    # Analyze
    results = [["Compound_ID", "Mean_Total_Area", "Mean_Filtrate_Area", "CV_Total", "CV_Filtrate", "Fraction_Unbound", "Percent_Protein_Bound", "QC_Status", "QC_Notes"]]
    
    pass_count = 0
    total_count = 0

    for c_id, data in compounds.items():
        total_reps = data['Total_Plasma']
        filtrate_reps = data['Filtrate']
        
        if not total_reps or not filtrate_reps:
            continue
            
        mean_total = statistics.mean(total_reps)
        mean_filtrate = statistics.mean(filtrate_reps)
        
        cv_total = calculate_cv(total_reps)
        cv_filtrate = calculate_cv(filtrate_reps)
        
        fu = mean_filtrate / mean_total if mean_total > 0 else 0
        pct_bound = (1 - fu) * 100
        
        status, notes = check_qc(cv_total, cv_filtrate)
        
        if status == "PASS":
            pass_count += 1
        total_count += 1
        
        results.append([
            c_id, 
            f"{mean_total:.0f}", 
            f"{mean_filtrate:.0f}", 
            f"{cv_total:.2f}", 
            f"{cv_filtrate:.2f}", 
            f"{fu:.4f}", 
            f"{pct_bound:.2f}", 
            status, 
            notes
        ])

    return results, pass_count, total_count

if __name__ == "__main__":
    input_file = "data/raw_lcms_data.csv"
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found. Run generate_data.py first.")
    else:
        results, passed, total = analyze_ppb_data(input_file)
        output_file = "data/processed_ppb_results.csv"
        
        with open(output_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerows(results)
            
        print(f"Analysis complete. Results saved to {output_file}")
        if total > 0:
            print(f"QC Pass Rate: {(passed/total)*100:.1f}%")
