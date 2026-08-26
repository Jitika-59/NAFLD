import pandas as pd
from sklearn.experimental import enable_iterative_imputer  # needed
from sklearn.impute import IterativeImputer

def iterative_imputation(df):
    num_cols = df.select_dtypes(include='number').columns
    
    imputer = IterativeImputer(random_state=0)
    df[num_cols] = imputer.fit_transform(df[num_cols])
    
    return df