import analyzer as analy

print("Enter File Name :")
file = input()

# starting of the programe
cvs_File = analy.load_csv(file)

# Error handling - check if file loaded successfully
if cvs_File is None:
    print("Failed to load CSV file. Exiting...")
    exit()

analy.get_summary(cvs_File)
missing_values = analy.get_missing_values(cvs_File)

# print summary
summary = analy.get_summary(cvs_File)
print("\n=== CSV File Summary ===")
print(f"Number of Columns: {summary['columns']}")
print(f"Number of Rows: {summary['rows']}")
print(f"Column Names: {summary['column_names']}")
print(f"Data Types: {summary['data_types']}\n")

# print missing values
print("=== Missing Values ===")
print(missing_values)

# print statistics
print("\n=== Statistics ===")
statistics = analy.get_statistics(cvs_File)
print(statistics)

# print duplicates
print("\n=== Duplicate Rows ===")
duplicates = analy.get_duplicates(cvs_File)
print(f"Number of duplicate rows: {duplicates}\n")

# print unique values
print("=== Unique Values per Column ===")
unique_values = analy.get_unique_values(cvs_File)
print(unique_values)

# clean data
print("\n=== Cleaning Data ===")
cleaned_data = analy.clean_data(cvs_File, method='drop')
print(f"Rows after cleaning: {len(cleaned_data)} (removed {len(cvs_File) - len(cleaned_data)} rows)")

# print column info
print("\n=== Column Information ===")
if len(summary['column_names']) > 0:
    first_column = summary['column_names'][0]
    print(f"Info for column '{first_column}':")
    print(analy.get_column_info(cvs_File, first_column))

# export analysis
print("\n=== Exporting Analysis ===")
analysis_report = {
    "summary": str(summary),
    "missing_values": str(missing_values),
    "duplicates": duplicates,
    "statistics": str(statistics)
}
analy.export_analysis(analysis_report, 'analysis_report.txt')
