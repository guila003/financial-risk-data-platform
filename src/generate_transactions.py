
from pathlib import Path
import random
import pandas as pd

#  Reproducibility
random.seed(42)

#  Define project directories
PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = PROJECT_ROOT / "data" / "source"

RAW_DIR = PROJECT_ROOT / "data" / "raw"

#  Load reference data
portfolios = pd.read_csv(RAW_DIR / "portfolios.csv")
instruments = pd.read_csv(RAW_DIR / "instruments.csv")
counterparties = pd.read_csv(RAW_DIR / "counterparties.csv")

#  Define generation parameters
TRANSACTIONS_PER_PAIR = 80
TOTAL_TRANSACTIONS = 2000

# Approximate reference prices in USD
base_prices = {
    "AAPL": 225,
    "MSFT": 500,
    "NVDA": 190,
    "AMZN": 230,
    "JPM": 300
}

#  business days ending on November 13, 2026
trading_dates = pd.bdate_range(
    end="2026-11-13",
    periods=100
)

transactions = []
transaction_number = 1

#  Generate transactions for every portfolio/instrument pair
for _, portfolio in portfolios.iterrows():

    for _, instrument in instruments.iterrows():

        current_position = 0

        # Generate 80 transactions for this pair
        for i in range(TRANSACTIONS_PER_PAIR):

            # Choose a date in chronological order
            date_index = round(
                i * (len(trading_dates) - 1)
                / (TRANSACTIONS_PER_PAIR - 1)
            )
            trade_date = trading_dates[date_index]

            # Decide whether to BUY or SELL
            if current_position == 0:
                side = "BUY"
            else:
                side = random.choice(["BUY", "SELL"])

            # Generate quantity and update position
            if side == "BUY":
                quantity = random.randint(10, 100)
                current_position += quantity

            else:
                quantity = random.randint(
                    1,
                    min(100, current_position)
                )
                current_position -= quantity

            # Generate a plausible transaction price
            base_price = base_prices[instrument["ticker"]]
            price = round(
                random.uniform(base_price * 0.95, base_price * 1.05),
                2
            )

            # Select a counterparty
            counterparty = random.choice(
                counterparties["counterparty_id"].tolist()
            )

            # Build the transaction
            transactions.append({
                "transaction_id": f"TXN_{transaction_number:06d}",
                "portfolio_id": portfolio["portfolio_id"],
                "instrument_id": instrument["instrument_id"],
                "counterparty_id": counterparty,
                "trade_date": trade_date.date(),
                "side": side,
                "quantity": quantity,
                "price": price,
                "currency": "USD"
            })

            transaction_number += 1

#  Convert transactions into a DataFrame
transactions_df = pd.DataFrame(transactions)

#  Sort transactions by execution date
transactions_df = transactions_df.sort_values(
    by=["trade_date", "transaction_id"]
)

#  Export the generated data
output_file = SOURCE_DIR / "transactions.csv"

transactions_df.to_csv(output_file, index=False)

#  Display execution summary
print("Transactions successfully generated.")
print(f"Output file: {output_file}")
print(f"Total transactions: {len(transactions_df)}")
print(f"BUY transactions: {(transactions_df['side'] == 'BUY').sum()}")
print(f"SELL transactions: {(transactions_df['side'] == 'SELL').sum()}")
print(f"Unique portfolios: {transactions_df['portfolio_id'].nunique()}")
print(f"Unique instruments: {transactions_df['instrument_id'].nunique()}")
