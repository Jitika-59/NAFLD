
def basic_info(df):
    return {
        "rows": len(df),
        "columns": list(df.columns)
    }

def missing_values(df):
    return df.isnull().sum().to_dict()

def summary_stats(df):
    return df.describe().to_dict()

def correlation(df):
    return df.corr(numeric_only=True).to_dict()

def outliers(df):
    outlier_dict = {}
    
    for col in df.select_dtypes(include='number').columns:
        q1 = df[col].quantile(0.25)
        q3 = df[col].quantile(0.75)
        iqr = q3 - q1
        
        outliers = ((df[col] < (q1 - 1.5 * iqr)) | 
                    (df[col] > (q3 + 1.5 * iqr))).sum()
        
        outlier_dict[col] = int(outliers)
    
    return outlier_dict