import pandas as pd

def analyze_csv_data(filepath: str, question: str) -> str:
    """
    Analyzes CSV data and answers questions using pandas operations.
    
    Use this tool when the user asks questions about CSV data such as:
    - Statistical summaries (mean, average, max, min, median)
    - Total or sum calculations
    - Filtering and grouping data by categories
    - Counting records or unique values
    - Data exploration and overview
    
    Examples of when to use:
    - "What is the average sales?"
    - "Show me the total revenue by region"
    - "What's the maximum price?"
    - "How many records are there?"
    - "Give me a summary of the data"
    
    Args:
        filepath: Absolute path to the CSV file
        question: Natural language question about the data
    
    Returns:
        A readable string with the analysis results
    """
    try:
        # Try different encodings
        encodings = ['utf-8', 'latin-1', 'iso-8859-1', 'cp1252']
        df = None
        
        for encoding in encodings:
            try:
                df = pd.read_csv(filepath, encoding=encoding)
                break
            except UnicodeDecodeError:
                continue
        
        if df is None:
            return "Error: Unable to read CSV file. Please check the file encoding."
        
        question_lower = question.lower()
        
        # Summary statistics (mean, max, min)
        if any(word in question_lower for word in ['mean', 'average', 'avg']):
            col = _extract_column(question, df.columns)
            if col:
                result = df[col].mean()
                return f"The mean of {col} is: {result:.2f}"
            numeric_cols = df.select_dtypes(include=['number']).columns
            return f"Mean values:\n{df[numeric_cols].mean().to_string()}"
        
        if 'max' in question_lower or 'maximum' in question_lower or 'highest' in question_lower:
            col = _extract_column(question, df.columns)
            if col:
                result = df[col].max()
                return f"The maximum of {col} is: {result}"
            numeric_cols = df.select_dtypes(include=['number']).columns
            return f"Maximum values:\n{df[numeric_cols].max().to_string()}"
        
        if 'min' in question_lower or 'minimum' in question_lower or 'lowest' in question_lower:
            col = _extract_column(question, df.columns)
            if col:
                result = df[col].min()
                return f"The minimum of {col} is: {result}"
            numeric_cols = df.select_dtypes(include=['number']).columns
            return f"Minimum values:\n{df[numeric_cols].min().to_string()}"
        
        # Total calculations
        if any(word in question_lower for word in ['total', 'sum']):
            col = _extract_column(question, df.columns)
            if col:
                result = df[col].sum()
                return f"The total of {col} is: {result:.2f}"
            numeric_cols = df.select_dtypes(include=['number']).columns
            return f"Total values:\n{df[numeric_cols].sum().to_string()}"
        
        # Filtering with group by
        if 'by' in question_lower or 'group' in question_lower or 'per' in question_lower:
            group_col = _extract_column(question, df.columns)
            if group_col:
                numeric_cols = df.select_dtypes(include=['number']).columns
                if len(numeric_cols) > 0:
                    agg_col = numeric_cols[0]
                    for col in numeric_cols:
                        if col.lower() in question_lower:
                            agg_col = col
                            break
                    
                    if 'mean' in question_lower or 'average' in question_lower:
                        result = df.groupby(group_col)[agg_col].mean()
                        return f"Mean {agg_col} by {group_col}:\n{result.to_string()}"
                    elif 'total' in question_lower or 'sum' in question_lower:
                        result = df.groupby(group_col)[agg_col].sum()
                        return f"Total {agg_col} by {group_col}:\n{result.to_string()}"
                    else:
                        result = df.groupby(group_col)[agg_col].agg(['sum', 'mean', 'count'])
                        return f"Statistics for {agg_col} by {group_col}:\n{result.to_string()}"
        
        # Count operations
        if 'count' in question_lower or 'how many' in question_lower:
            col = _extract_column(question, df.columns)
            if col:
                return f"Count of {col}: {df[col].count()}\nUnique values: {df[col].nunique()}"
            return f"Total rows: {len(df)}"
        
        # Default: provide overview
        return f"""Data Overview:
- Rows: {df.shape[0]}, Columns: {df.shape[1]}
- Columns: {', '.join(df.columns.tolist())}

Summary Statistics:
{df.describe().to_string()}

First 5 rows:
{df.head().to_string()}"""
        
    except Exception as e:
        return f"Error analyzing CSV: {str(e)}"

def _extract_column(question: str, columns):
    """Extract column name from question by matching against available columns."""
    question_lower = question.lower()
    for col in columns:
        if col.lower() in question_lower:
            return col
    return None
