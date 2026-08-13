import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf


def fetch_tsmc_data(start_date: str = "2024-01-01", end_date: str = "2026-08-13"):
    """Fetch Taiwan Semiconductor Manufacturing Company (TSMC) historical price data."""
    tickers = ["2330.TW", "2330.TWO"]

    for ticker in tickers:
        try:
            data = yf.download(
                tickers=ticker,
                start=start_date,
                end=end_date,
                interval="1d",
                auto_adjust=False,
                progress=False,
                threads=True,
            )

            if not data.empty:
                data = data.rename_axis("Date")
                data.index = pd.to_datetime(data.index)
                return data, ticker
        except Exception:
            continue

    raise RuntimeError("Unable to fetch TSMC stock data from Yahoo Finance.")


def main():
    try:
        data, ticker = fetch_tsmc_data()

        print(f"成功抓取 {ticker} 的股價資料")
        print(data.head())
        print("\n資料總筆數:", len(data))

        output_csv = "TSMC_2330_stock_data.csv"
        data.to_csv(output_csv)
        print(f"\n已存成 CSV: {output_csv}")

        plt.figure(figsize=(12, 6))
        plt.plot(data.index, data["Close"], label="收盤價", color="royalblue")
        plt.title(f"{ticker} 股價趨勢")
        plt.xlabel("日期")
        plt.ylabel("價格")
        plt.grid(True, linestyle="--", alpha=0.5)
        plt.legend()
        plt.tight_layout()
        plt.show()

    except Exception as exc:
        print(f"抓取資料失敗: {exc}")


if __name__ == "__main__":
    main()
