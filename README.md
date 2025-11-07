# CSV Hours Aggregator by Issue Key

## Description
This Python script processes one or more CSV files containing issue tracking data and aggregates hours by issue key. Each input file generates a corresponding output file with "_processed" appended to the filename.

## Requirements
- Python 3.6 or higher
- pandas library

Install pandas if needed:
```bash
pip install pandas
```

## Input Format
Your CSV files must contain at least these two columns:
- `issueKey`: The issue identifier (e.g., ABC-1, XYZ-100)
- `Hrs`: The number of hours (numeric value)

Example input:
```csv
issueKey,Column a,Column b,Hrs
ABC-1,X,X,3
ABC-1,X,X,3
ABC-2,X,X,2
```

## Usage

### Process a single file:
```bash
python sum_hours_by_issue.py data.csv
```
Output: `data_processed.csv`

### Process multiple files:
```bash
python sum_hours_by_issue.py data1.csv data2.csv data3.csv
```
Outputs: `data1_processed.csv`, `data2_processed.csv`, `data3_processed.csv`

### Process all CSV files in a directory:
```bash
python sum_hours_by_issue.py *.csv
```

## Output Format
The output CSV files contain:
- `issueKey`: The unique issue identifier
- `Total_Hrs`: Sum of all hours for that issue

Example output:
```csv
issueKey,Total_Hrs
ABC-1,9
ABC-2,4
```

## Features
- ✅ Processes multiple files in a single command
- ✅ Automatic output file naming with "_processed" suffix
- ✅ Groups and sums hours by issue key
- ✅ Handles invalid/non-numeric hour values gracefully
- ✅ Provides detailed console output with statistics
- ✅ Summary report for batch processing
- ✅ Error handling for missing files or columns

## Example Session
```bash
$ python sum_hours_by_issue.py sample_data.csv sample_data2.csv

############################################################
# Processing 2 file(s)
############################################################

============================================================
Processing: sample_data.csv
============================================================

📊 Summary:
issueKey  Total_Hrs
   ABC-1          9
   ABC-2          4

📈 Statistics:
   Total Issues: 2
   Total Hours: 13

✅ Results saved to: sample_data_processed.csv

============================================================
Processing: sample_data2.csv
============================================================

📊 Summary:
issueKey  Total_Hrs
   XYZ-1          9
   XYZ-2          6

📈 Statistics:
   Total Issues: 2
   Total Hours: 15

✅ Results saved to: sample_data2_processed.csv

############################################################
# FINAL SUMMARY
############################################################

✅ Successfully processed: 2 file(s)
   sample_data.csv → sample_data_processed.csv
   sample_data2.csv → sample_data2_processed.csv
```

## Error Handling
The script will:
- Check if input files exist before processing
- Validate that required columns are present
- Convert non-numeric hour values to NaN and report them
- Provide clear error messages
- Continue processing other files if one fails

## Notes
- Output files are created in the same directory as the input files
- Existing processed files will be overwritten
- The script sorts results by issueKey for better readability
