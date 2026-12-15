# Day 20 – Exploratory Data Analysis

## Dataset
Wine dataset from Scikit-learn.

## Research Question
Which chemical features of wine are most strongly related to its wine class, and how do these features differ between the three classes?

## Key Findings

1. **Dataset size:** The dataset contains 178 wine samples and 14 columns, including 13 chemical features and one target column.

2. **Missing values:** There are zero missing values across all 14 columns.

3. **Outliers:** The IQR method identified 21 potential outlier values across the numerical features.

4. **Strongest correlations:** Flavanoids (-0.8475), OD280/OD315 (-0.7882) and total phenols (-0.7192) showed the strongest absolute correlations with the target.

5. **Class comparison:** Class 0 had the highest average flavanoids (2.98) and total phenols (2.84), while Class 2 had the highest average color intensity (7.40).

## Conclusion
Exploratory Data Analysis helped me understand the dataset, inspect missing values, identify potential outliers, examine correlations and compare features across wine classes. These findings provide a foundation for future machine learning tasks.