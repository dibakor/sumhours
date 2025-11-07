#!/usr/bin/env python3
"""
Script to sum hours by issueKey from CSV files.
Usage: python sum_hours_by_issue.py <input_csv_file1> [input_csv_file2] [...]
"""

import pandas as pd
import sys
import os
from pathlib import Path


def generate_output_filename(input_file):
    """
    Generate output filename by adding '_processed' before the file extension.
    
    Args:
        input_file (str): Path to input CSV file
    
    Returns:
        str: Output filename with '_processed' suffix
    """
    path = Path(input_file)
    # Get the stem (filename without extension) and suffix (extension)
    output_name = f"{path.stem}_processed{path.suffix}"
    # Keep the file in the same directory as the input
    output_path = path.parent / output_name
    return str(output_path)


def sum_hours_by_issue(input_file):
    """
    Read a CSV file and sum hours by issueKey.
    
    Args:
        input_file (str): Path to input CSV file
    
    Returns:
        tuple: (success: bool, output_file: str, result: pd.DataFrame or None)
    """
    try:
        # Read the CSV file
        print(f"\n{'='*60}")
        print(f"Processing: {input_file}")
        print('='*60)
        
        df = pd.read_csv(input_file)
        
        # Verify required columns exist
        required_columns = ['issueKey', 'Hrs']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            print(f"❌ Error: Missing required columns: {missing_columns}")
            print(f"   Available columns: {list(df.columns)}")
            return False, None, None
        
        # Convert Hrs to numeric, handling any non-numeric values
        df['Hrs'] = pd.to_numeric(df['Hrs'], errors='coerce')
        
        # Remove rows where Hrs is NaN (if any conversion failed)
        initial_rows = len(df)
        df = df.dropna(subset=['Hrs'])
        if len(df) < initial_rows:
            print(f"⚠️  Warning: Removed {initial_rows - len(df)} rows with invalid hour values")
        
        # Group by issueKey and sum the hours
        result = df.groupby('issueKey', as_index=False)['Hrs'].sum()
        
        # Rename column for clarity
        result.columns = ['issueKey', 'Total_Hrs']
        
        # Sort by issueKey for better readability
        result = result.sort_values('issueKey')
        
        # Generate output filename
        output_file = generate_output_filename(input_file)
        
        # Save results
        result.to_csv(output_file, index=False)
        
        # Print summary
        print(f"\n📊 Summary:")
        print(result.to_string(index=False))
        print(f"\n📈 Statistics:")
        print(f"   Total Issues: {len(result)}")
        print(f"   Total Hours: {result['Total_Hrs'].sum()}")
        print(f"\n✅ Results saved to: {output_file}")
        
        return True, output_file, result
        
    except FileNotFoundError:
        print(f"❌ Error: File '{input_file}' not found.")
        return False, None, None
    except ValueError as e:
        print(f"❌ Error: {e}")
        return False, None, None
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False, None, None


def main():
    """Main function to handle command line arguments."""
    if len(sys.argv) < 2:
        print("Usage: python sum_hours_by_issue.py <input_csv_file1> [input_csv_file2] [...]")
        print("\nProcesses one or more CSV files and creates output files with '_processed' suffix")
        print("\nExamples:")
        print("  python sum_hours_by_issue.py data.csv")
        print("  python sum_hours_by_issue.py data1.csv data2.csv data3.csv")
        print("  python sum_hours_by_issue.py *.csv")
        print("\nOutput:")
        print("  data.csv → data_processed.csv")
        print("  report.csv → report_processed.csv")
        sys.exit(1)
    
    input_files = sys.argv[1:]
    
    # Check that all files exist
    missing_files = [f for f in input_files if not os.path.exists(f)]
    if missing_files:
        print(f"❌ Error: The following files do not exist:")
        for f in missing_files:
            print(f"   - {f}")
        sys.exit(1)
    
    # Process each file
    print(f"\n{'#'*60}")
    print(f"# Processing {len(input_files)} file(s)")
    print(f"{'#'*60}")
    
    results = []
    for input_file in input_files:
        success, output_file, result = sum_hours_by_issue(input_file)
        results.append({
            'input': input_file,
            'output': output_file,
            'success': success
        })
    
    # Print final summary
    print(f"\n{'#'*60}")
    print("# FINAL SUMMARY")
    print(f"{'#'*60}")
    
    successful = [r for r in results if r['success']]
    failed = [r for r in results if not r['success']]
    
    print(f"\n✅ Successfully processed: {len(successful)} file(s)")
    for r in successful:
        print(f"   {r['input']} → {r['output']}")
    
    if failed:
        print(f"\n❌ Failed to process: {len(failed)} file(s)")
        for r in failed:
            print(f"   {r['input']}")
    
    print(f"\n{'#'*60}\n")
    
    # Exit with appropriate code
    sys.exit(0 if len(failed) == 0 else 1)


if __name__ == "__main__":
    main()
