```python
#!/usr/bin/env python3

import pandas as pd

def clean_data(data_path):
    # Load the dataset
    df = pd.read_csv(data_path)
    
    # Remove rows with missing values
    df.dropna(inplace=True)
    
    # Convert column types
    df['date'] = pd.to_datetime(df['date'])
    
    # Handle outliers
    Q1 = df.quantile(0.25)
    Q3 = df.quantile(0.75)
    IQR = Q3 - Q1
    df = df[(df['value'] >= Q1 - 1.5 * IQR) & (df['value'] <= Q3 + 1.5 * IQR)]
    
    # Save the cleaned dataset
    df.to_csv('cleaned_data.csv', index=False)
    
    return "Data cleaning completed."

# Example usage
clean_data('data.csv')
```
