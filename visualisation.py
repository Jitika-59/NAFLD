import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np  
import yellowbrick as yb
import missingno as msno
 
'''Demographics
Age, Gender
 2. Body Metrics
BMI, Height, Weight, Waist, Hip
 3. Diseases (binary)
Diabetes, Hypertension, Hyperlipidemia
Metabolic syndrome
 4. Liver markers
AST, ALT, ALP, GGT
 5. Lipid profile
Cholesterol, HDL, LDL, Triglycerides
 6. Advanced targets
Fibrosis, Steatosis, NAS score
Disease type

1. Distribution plots
Age
BMI
Glucose
Cholesterol
Insight:
Detect skewness
abnormal ranges'''

def plot_distribution(df, feature):
    feature = ['Age', 'Glucose', 'BMI', 'Cholesterol']
    fig = px.histogram(df, x=feature, nbins=30, title=f'Distribution of {feature}')
    fig.update_layout(xaxis_title=feature, yaxis_title='Count')
    fig.show()

'''2. Correlation Heatmap (MOST IMPORTANT)
Use:
All numeric columns
Insight:
BMI ↔ Glucose
ALT ↔ AST
Insulin ↔ HOMA'''

def plot_correlation_matrix(df):
    corr_matrix = df.corr()
    fig = px.imshow(corr_matrix, text_auto=True, aspect="auto", color_continuous_scale='RdBu_r', title='Correlation Matrix')
    fig.update_layout(xaxis_title='Features', yaxis_title='Features')
    fig.show()

'''3. Boxplots (Outliers)
Use:
BMI
Glucose
Liver enzymes
Insight:
detect extreme patients'''

def plot_outliers(df, feature):
    feature = ['BMI', 'Glucose', 'ALT', 'AST']
    fig = px.box(df, y=feature, title=f'Outliers Distribution of {feature}')
    fig.update_layout(yaxis_title=feature)
    fig.show()

'''4. Disease vs Feature (VERY IMPORTANT)
Examples:
BMI vs Fibrosis
Glucose vs Diabetes
ALT vs NASH
Insight:
risk factors'''

def plot_disease_vs_feature(df, feature, target):
    target = ['Fibrosis', 'Diabetes', 'NASH']
    feature = ['BMI', 'Glucose', 'ALT']
    fig = px.box(df, x=target, y=feature, title=f'{feature} vs {target}')
    fig.update_layout(xaxis_title=target, yaxis_title=feature)
    fig.show()

'''5. Count plots (Categorical)
Use:
Gender
Smoking
Disease type
Insight:
population distribution'''

def plot_categorical_distribution(df, feature):
    feature = ['Gender', 'Smoking', 'Disease type']
    fig = px.histogram(df, x=feature, title=f'Distribution of {feature}')
    fig.update_layout(xaxis_title=feature, yaxis_title='Count')
    fig.show()


'''6. Pairplot (ADVANCED)
BMI, Glucose, Insulin, HOMA
relationships + clustering'''
def feature_relationships(df, features):
    features = ['BMI', 'Glucose', 'Insulin', 'HOMA']
    fig = px.scatter_matrix(df, dimensions=features, title='Feature Relationships')
    fig.update_layout(height=800, width=800)
    fig.show()

'''7. Missing Value Visualization'''
def plot_missing_values(df):
    msno.matrix(df)
    msno.bar(df)
    msno.heatmap(df)
    msno.dendrogram(df)

'''8. Feature Importance (ML)
 After training model:
BMI
Glucose
ALT'''
def plot_feature_importance(model, feature_names):
    feature_names = ['BMI', 'Glucose', 'ALT']
    importance = model.feature_importances_
    fig = go.Figure([go.Bar(x=feature_names, y=importance)])
    fig.update_layout(title='Feature Importance', xaxis_title='Features', yaxis_title='Importance')
    fig.show()

'''9. Target vs Features (CRITICAL)
Fibrosis
NASH
Disease type
Compare with:
BMI
Age
Lipids'''
def plot_target_vs_features(df, target, features):
    target = ['Fibrosis', 'NASH', 'Disease type']
    features = ['BMI', 'Age', 'Cholesterol', 'HDL']
    for feature in features:
        fig = px.box(df, x=target, y=feature, title=f'{feature} vs {target}')
        fig.update_layout(xaxis_title=target, yaxis_title=feature)
        fig.show()

'''10. Medical-specific combos (VERY IMPRESSIVE)
BMI vs HOMA (insulin resistance)
Glucose vs HbA1c
ALT vs AST ratio
Cholesterol vs HDL'''
def plot_medical_combos(df, feature_x, feature_y):
    feature_x = ['BMI', 'Glucose', 'ALT', 'Cholesterol']
    feature_y = ['HOMA', 'HbA1c', 'AST', 'HDL']
    fig = px.scatter(df, x=feature_x, y=feature_y, title=f'{feature_x} vs {feature_y}')
    fig.update_layout(xaxis_title=feature_x, yaxis_title=feature_y)
    fig.show()

'''1. Histogram (Age, BMI, Glucose)
2. Correlation heatmap
3. Boxplot (BMI, ALT)
4. Disease vs feature (BMI vs Fibrosis)
5. Countplot (Gender, Smoking)
6. Feature importance (ML)
'''



         