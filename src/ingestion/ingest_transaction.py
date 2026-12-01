from pathlib import Path
import shutil 
PROJECT_ROOT = Path(__file__).resolve().parents[2]

SOURCE_DIR = PROJECT_ROOT / "data" / "source"
RAW_DIR = PROJECT_ROOT / "data" / "raw"

SOURCE_FILE = SOURCE_DIR / "transactions.csv"

if not SOURCE_FILE.exists() :
    raise FileNotFoundError(
        f"source file not found {SOURCE_FILE}"
    )
#  Create the Raw directory if necessary
RAW_DIR.mkdir(parents=True, exist_ok=True)

#  Copy the file without modifying its content
RAW_FILE = RAW_DIR / "transactions.csv"
shutil.copy2(SOURCE_FILE, RAW_FILE)

#  Display execution summary
print("Transaction ingestion completed successfully.")
print(f"Source: {SOURCE_FILE}")
print(f"Destination: {RAW_FILE}")
print(f"File size: {RAW_FILE.stat().st_size} bytes")