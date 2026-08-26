from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
import os
from fastapi.responses import HTMLResponse

from preprocessing import iterative_imputation
from analysis import basic_info
from analysis import missing_values
from analysis import summary_stats
from analysis import correlation
from analysis import outliers

from visualisation import plot_feature_importance
from visualisation import plot_medical_combos
from visualisation import plot_target_vs_features
from visualisation import plot_missing_values
from visualisation import feature_relationships

app = FastAPI()

# load dataset once
df = pd.read_excel("/Users/jitikagupta/Desktop/NAFLD/NAFLD.xlsx")

data = df.copy()

@app.get("/view", response_class=HTMLResponse)
def view_excel():
    df = pd.read_excel("/Users/jitikagupta/Desktop/NAFLD/NAFLD.xlsx")   # read excel
    html_table = df.to_html()         # convert to HTML
    return html_table                 # show in browser

@app.get("/NAFLD")
def get_nafld_info():
    return '''NAFLD : Non-alcoholic fatty liver disease (NAFLD) is a condition where excess fat builds up in the liver of people who drink little or no alcohol. It can lead to inflammation and scarring of the liver, and in severe cases, it can progress to cirrhosis or liver cancer.Nonalcoholic fatty liver disease (NAFLD) is a condition in which fat builds up in your liver. Nonalcoholic fatty liver (NAFL) and nonalcoholic steatohepatitis (NASH) are types of NAFLD. If you have NASH, you have inflammation and liver damage, along with fat in your liver.
                        NAFLD: Two women in a kitchen preparing food together
                        Symptoms & Causes
                        Usually, nonalcoholic fatty liver disease (NAFLD) is a silent disease with few or no symptoms. Certain health conditions and diseases—including obesity, metabolic syndrome, and type 2 diabetes—make you more likely to develop NAFLD.
                        Diagnosis
                        Doctors use your medical history, a physical exam, and tests to diagnose nonalcoholic fatty liver disease (NAFLD). Doctors may use blood tests, imaging tests, and liver biopsy to diagnose NAFLD and tell the difference between nonalcoholic fatty liver (NAFL) or nonalcoholic steatohepatitis (NASH).
                        Treatment
                        Doctors recommend weight loss to treat nonalcoholic fatty liver disease (NAFLD), which is either nonalcoholic fatty liver (NAFL) or nonalcoholic steatohepatitis (NASH). Weight loss can reduce fat, inflammation, and fibrosis in the liver. No medicines have been approved to treat NAFLD or NASH.
                        Eating, Diet, & Nutrition
                        You may be able to prevent nonalcoholic fatty liver disease (NAFLD)—nonalcoholic fatty liver (NAFL) or nonalcoholic steatohepatitis (NASH)—by eating a healthy diet and maintaining a healthy weight. If you have NAFLD, your doctor may recommend weight loss and diet changes.
                        Research    
                        Researchers are studying nonalcoholic fatty liver disease (NAFLD) to learn more about the condition and find better ways to diagnose, treat, and prevent it. Research is ongoing to find medicines to treat NAFLD and NASH.
                        
                        Patient Information
                        Patient No.: Patient number (for identification purposes).
                            Age: Patient's age.
                            Gender (Female=1, Male=2): Gender (Female = 1, Male = 2).
                            Height: Patient's height (in cm).
                            Weight: Patient's weight (in kg).
                            Body Mass Index: Body mass index (BMI).
                            Body Measurements
                            Waist Circumference: Waist circumference (cm).
                            Hip Circumference: Hip circumference (cm).
                            Blood Pressure
                            Systolic Blood Pressure: Systolic (high) blood pressure.
                            Diastolic Blood Pressure: Diastolic (low) blood pressure.
                            Disease Status
                            Diabetes Mellitus (No=0, Yes=1): Is there diabetes? (No = 0, Yes = 1).
                            Hypertension (No=0, Yes=1): Is there hypertension? (No = 0, Yes = 1)
                            Hyperlipidemia (No=0, Yes=1): Is there hyperlipidemia? (No = 0, Yes = 1)
                            Metabolic syndrome (No=0, Yes=1): Is there metabolic syndrome? (No = 0, Yes = 1)
                            Smoking Status
                            Smoking Status:
                            1 = Never smoked
                            2 = Quit smoking
                            3 = Currently smoking.
                            Liver Function Tests
                            AST: Aspartate aminotransferase (liver enzyme).
                            ALT: Alanine aminotransferase (liver enzyme).
                            ALP: Alkaline phosphatase.
                            GGT: Gamma-glutamyl transferase.
                            LDH: Lactate dehydrogenase.
                            Bilirubin and Proteins
                            Total Bilirubin: Total bilirubin level.
                            Direct Bilirubin: Direct bilirubin level.
                            Total Protein: Total protein level.
                            Albumin: Albumin level.
                            Lipid Profile
                            Total Cholesterol: Total cholesterol.
                            Triglycerides: Triglyceride level.
                            HDL: High-density lipoprotein.
                            LDL: Low-density lipoprotein.
                            Kidney Functions
                            Microalbumin Spot Urine: Microalbumin level in urine.
                            Microalbumin/Creatinine Ratio: Microalbumin/creatinine ratio.
                            Thyroid and Muscle Functions
                            TSH: Thyroid-stimulating hormone level.
                            CK: Creatine kinase level.
                            Blood Values
                            Leukocyte: Leukocyte (white blood cell) count.
                            Hemoglobin: Hemoglobin value.
                            Platelet: Platelet count.
                            Mean Corpuscular Volume: Mean corpuscular volume.
                            Mean Platelet Volume: Average platelet volume.
                            Clotting and Vitamins
                            PT: Prothrombin time.
                            INR: International Normalized Ratio.
                            Vitamin D: Vitamin D level.
                            Other Blood Tests
                            Ferritin: Ferritin (iron storage protein).
                            Ceruloplasmin: Ceruloplasmin (copper transport protein).
                            C-Peptide: C-peptide level.
                            Blood Sugar and Insulin Resistance
                            Glucose: Blood sugar level.
                            Insulin: Insulin level.
                            HOMA: Homeostatic model assessment (measurement of insulin resistance).
                            Insulin resistance according to HOMA: Insulin resistance status (Present = 1, Absent = 2).
                            Other Biochemical Values
                            Uric Acid: Uric acid level.
                            BUN: Blood urea nitrogen.
                            Creatinine: Creatinine level.
                            Hemoglobin - A1C: HbA1C (blood sugar level over the last 3 months).
                            Signs of Liver Disease
                            Steatosis: Is there fatty liver disease?
                            Activity: Disease activity.
                            Fibrosis: Level of fibrosis.
                            NAS score according to Kleiner: NAS score according to Kleiner.
                            NAS score >= 4 and Fibrosis >= 2: NAS score ≥ 4 and Fibrosis ≥ 2 (1 = Yes, 0 = No).
                            Fibrosis Status
                            Fibrosis status: Fibrosis status (0 = Absent, 1 = Present).
                            Significant Fibrosis: Significant fibrosis status (Fibrosis 2 and above).
                            Advanced Fibrosis: Advanced fibrosis status (Fibrosis 3 and above).
                            Cirrhosis: Cirrhosis status (Fibrosis 4).
                            Diagnosis and Disease Severity
                            Diagnosis according to SAF: (1 = NASH, 2 = NAFL).
                            Type of Disease: (1 = Mild disease, 2 = Severe disease).
                            Cystic fibrosis is a genetic disease that causes sticky and thick mucus to build up in the lungs, pancreas, and other organs due to abnormalities in the cells of glands that produce sweat and mucus. In people with cystic fibrosis, thick, sticky mucus negatively affects the lungs and obstructs the airways, making breathing difficult. This mucus buildup also blocks the ducts in the pancreas, causing problems with the digestion of food. Common symptoms of cystic fibrosis, because it affects the lungs, include a productive cough, shortness of breath, and sinus congestion. Treatment for cystic fibrosis generally focuses on clearing the lungs and proper nutrition.'''

@app.get("/eda", response_class=HTMLResponse)
def eda():
    local_data = data.copy()
    
    # Missing values before imputation
    missing_before = missing_values(local_data)
    
    # Apply iterative imputation
    local_data = iterative_imputation(local_data)
    
    # Missing values after imputation
    missing_after = missing_values(local_data)
    
    basic = basic_info(local_data)
    summary = summary_stats(local_data)
    corr = correlation(local_data)
    outl = outliers(local_data)
    
    # Helper to make table from dict
    def dict_to_table(d, title):
        rows = "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in d.items())
        return f"<h3>{title}</h3><table border='1'><tr><th>Column</th><th>Value</th></tr>{rows}</table>"
    
    # For summary (nested dict)
    summary_table = "<h3>Summary Statistics</h3><table border='1'>"
    if summary:
        # Get all stats
        stats = list(summary.keys())
        cols = list(summary[stats[0]].keys()) if stats else []
        summary_table += "<tr><th>Statistic</th>" + "".join(f"<th>{col}</th>" for col in cols) + "</tr>"
        for stat in stats:
            summary_table += f"<tr><td>{stat}</td>" + "".join(f"<td>{summary[stat].get(col, 'N/A')}</td>" for col in cols) + "</tr>"
    summary_table += "</table>"
    
    # For correlation (matrix)
    corr_table = "<h3>Correlation</h3><table border='1'>"
    if corr:
        cols = list(corr.keys())
        corr_table += "<tr><th></th>" + "".join(f"<th>{col}</th>" for col in cols) + "</tr>"
        for row in cols:
            corr_table += f"<tr><td>{row}</td>" + "".join(f"<td>{corr[row].get(col, 'N/A')}</td>" for col in cols) + "</tr>"
    corr_table += "</table>"
    
    html = f"""
    <html>
    <head><title>EDA Results</title><style>table {{ width: 100%; table-layout: fixed; }} td, th {{ word-wrap: break-word; }}</style></head>
    <body>
    <h1>Exploratory Data Analysis</h1>
    <h2>Basic Info</h2>
    <table border='1'>
    <tr><th>Rows</th><td>{basic['rows']}</td></tr>
    <tr><th>Columns</th><td>{', '.join(basic['columns'])}</td></tr>
    </table>
    
    {dict_to_table(missing_before, "Missing Values Before Imputation")}
    {dict_to_table(missing_after, "Missing Values After Imputation")}
    {summary_table}
    {corr_table}
    {dict_to_table(outl, "Outliers")}
    </body>
    </html>
    """
    return html

@app.get("/visualisation", response_class=HTMLResponse)
def visualisation():
    return 