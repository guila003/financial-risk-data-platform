from pathlib import Path
import pandas as pd

# 1. Define project directories
PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "data" / "raw"

# Create the output directory if it does not exist
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

#create portofolio
portfolios = pd.DataFrame([
    {
        "portfolio_id": "PORT_001",
        "portfolio_name": "US Equity Growth",
        "base_currency": "USD"
    },
    {
        "portfolio_id": "PORT_002",
        "portfolio_name": "US Equity Value",
        "base_currency": "USD"
    },
    {
        "portfolio_id": "PORT_003",
        "portfolio_name": "Technology Focus",
        "base_currency": "USD"
    },
    {
        "portfolio_id": "PORT_004",
        "portfolio_name": "Financial Sector",
        "base_currency": "USD"
    },
    {
        "portfolio_id": "PORT_005",
        "portfolio_name": "Diversified Equity",
        "base_currency": "USD"
    }
])

# 3. Create instruments reference data
instruments = pd.DataFrame([
    {
        "instrument_id": "INST_001",
        "ticker": "AAPL",
        "instrument_name": "Apple Inc.",
        "asset_type": "EQUITY",
        "currency": "USD"
    },
    {
        "instrument_id": "INST_002",
        "ticker": "MSFT",
        "instrument_name": "Microsoft Corporation",
        "asset_type": "EQUITY",
        "currency": "USD"
    },
    {
        "instrument_id": "INST_003",
        "ticker": "NVDA",
        "instrument_name": "NVIDIA Corporation",
        "asset_type": "EQUITY",
        "currency": "USD"
    },
    {
        "instrument_id": "INST_004",
        "ticker": "AMZN",
        "instrument_name": "Amazon.com Inc.",
        "asset_type": "EQUITY",
        "currency": "USD"
    },
    {
        "instrument_id": "INST_005",
        "ticker": "JPM",
        "instrument_name": "JPMorgan Chase & Co.",
        "asset_type": "EQUITY",
        "currency": "USD"
    }
])

# 4. Create counterparties reference data
counterparties = pd.DataFrame([
    {
        "counterparty_id": "CP_001",
        "counterparty_name": "Northstar Securities",
        "counterparty_type": "BROKER"
    },
    {
        "counterparty_id": "CP_002",
        "counterparty_name": "Meridian Capital",
        "counterparty_type": "BANK"
    },
    {
        "counterparty_id": "CP_003",
        "counterparty_name": "Atlas Financial",
        "counterparty_type": "FINANCIAL_INSTITUTION"
    },
    {
        "counterparty_id": "CP_004",
        "counterparty_name": "Summit Brokerage",
        "counterparty_type": "BROKER"
    },
    {
        "counterparty_id": "CP_005",
        "counterparty_name": "Bluepeak Investments",
        "counterparty_type": "OTHER"
    }
])

# Save reference data to CSV files
portfolios.to_csv(OUTPUT_DIR / "portfolios.csv", index = False)
instruments.to_csv(OUTPUT_DIR / "instruments.csv", index = False)
counterparties.to_csv(OUTPUT_DIR / "counterparties.csv", index = False)

# 6. Display execution summary
print("Reference data successfully generated.")
print(f"Output directory: {OUTPUT_DIR}")
print(f"Portfolios: {len(portfolios)}")
print(f"Instruments: {len(instruments)}")
print(f"Counterparties: {len(counterparties)}")