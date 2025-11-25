# Data Analysis using Pandas and NumPy
import pandas as pd
import numpy as np
from pathlib import Path
import sys
import shutil
import tempfile

# Path to the Excel file (use raw string to avoid backslash escapes)
file_path = Path(r"C:\Users\aletis2\OneDrive - Medtronic PLC\Microsoft Copilot Chat Files\BI-300-00778 REV P BOM.xlsx")

def main():
	try:
		df = pd.read_excel(file_path)
	except FileNotFoundError:
		print(f"Error: file not found: {file_path}", file=sys.stderr)
		return
	except PermissionError as e:
		print(f"PermissionError reading Excel file: {e}\nAttempting to copy to a temporary file and retry...", file=sys.stderr)
		try:
			with tempfile.NamedTemporaryFile(prefix="bom_copy_", suffix=".xlsx", delete=False) as tmp:
				tmp_path = Path(tmp.name)
			shutil.copy2(file_path, tmp_path)
			df = pd.read_excel(tmp_path)
			print(f"Successfully read from temporary copy: {tmp_path}")
		except Exception as e2:
			print(f"Retry failed: {e2}", file=sys.stderr)
			return
	except Exception as e:
		print(f"Error reading Excel file: {e}", file=sys.stderr)
		return

	# display the first 5 rows of the dataframe
	print("First 5 rows:")
	print(df.head())

	# display the summary statistics of the dataframe
	print("\nSummary statistics (numeric columns):")
	print(df.describe())

	# check for missing values in the dataframe
	print("\nMissing values per column:")
	print(df.isnull().sum())

	# fill missing values for numeric columns with the mean
	numeric_cols = df.select_dtypes(include=[np.number]).columns
	if len(numeric_cols) > 0:
		means = df[numeric_cols].mean()
		df[numeric_cols] = df[numeric_cols].fillna(means)
		print("\nFilled missing values in numeric columns with column means.")
	else:
		print("\nNo numeric columns found to fill.")

	# display the updated dataframe head
	print("\nUpdated first 5 rows:")
	print(df.head())

	# find the reference-designator column (case-insensitive common variations)
	def find_refdes_column(df):
		candidates = ["refdes", "ref des", "ref_des", "ref_designator", "ref", "refdesig"]
		cols_lower = {c.lower().strip(): c for c in df.columns}
		for cand in candidates:
			if cand in cols_lower:
				return cols_lower[cand]
		# fallback: look for any column name that contains "ref" and "d" (heuristic)
		for orig in df.columns:
			low = orig.lower()
			if "ref" in low and ("des" in low or "d" in low):
				return orig
		return None

	refcol = find_refdes_column(df)
	if refcol is None:
		print("\nWarning: could not find a reference-designator column (e.g. 'Refdes').")
	else:
		# normalize the reference-designator column name to 'Refdes'
		if refcol != 'Refdes':
			# rename the detected column to the canonical 'Refdes' name
			df.rename(columns={refcol: 'Refdes'}, inplace=True)
			refcol = 'Refdes'
		# treat empty strings and NaN as missing
		missing_mask = df[refcol].isnull() | df[refcol].astype(str).str.strip().eq("")
		missing_df = df[missing_mask]
		missing_count = len(missing_df)
		print(f"\nReference-designator column: '{refcol}' — missing entries: {missing_count}")
		if missing_count > 0:
			# show relevant columns for context if present
			keys = []
			for name in ["Part Number", "Description", "Qty", refcol]:
				if name in df.columns and name not in keys:
					keys.append(name)
			if not keys:
				keys = [refcol]

			print("\nRows with missing reference designators (showing key columns):")
			print(missing_df[keys].head(50).to_string(index=False))

			# Save results to CSV and Excel next to the source file; if that fails, fall back to temp dir
			out_dir = file_path.parent
			csv_path = out_dir / "missing_refdes.csv"
			xlsx_path = out_dir / "missing_refdes.xlsx"
			saved_paths = []
			# CSV
			try:
				missing_df.to_csv(csv_path, index=False)
				saved_paths.append(str(csv_path))
			except Exception:
				try:
					tmp_csv = Path(tempfile.gettempdir()) / "missing_refdes.csv"
					missing_df.to_csv(tmp_csv, index=False)
					saved_paths.append(str(tmp_csv))
				except Exception as e:
					print(f"Failed to save CSV to both target and temp: {e}")
			# Excel
			try:
				missing_df.to_excel(xlsx_path, index=False)
				saved_paths.append(str(xlsx_path))
			except Exception:
				try:
					tmp_xlsx = Path(tempfile.gettempdir()) / "missing_refdes.xlsx"
					missing_df.to_excel(tmp_xlsx, index=False)
					saved_paths.append(str(tmp_xlsx))
				except Exception as e:
					print(f"Failed to save Excel to both target and temp: {e}")
			if saved_paths:
				print(f"\nSaved missing rows to: {', '.join(saved_paths)}")

if __name__ == "__main__":
	main()
