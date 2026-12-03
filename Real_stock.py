import akshare as ak
import pandas as pd
import matplotlib.pyplot as plt

print("正在从网络下载真实数据...")
df = ak.stock_zh_a_hist_sina(symbol="sz300750",start_date="20250101", end_date="20251231", adjust="qfq")

df['date'] = pd.to_datetime(df['date'])
df.set_index('date', inplace=True)
df.rename(columns={'close': 'Close', 'volume': 'Volume'}, inplace=True)

df = df[['Close', 'Volume']]

df['Pct_change'] = df['Close'].pct_change()
df['MA5'] = df['Close'].rolling(window=5).mean()
df['MA20'] = df['Close'].rolling(window=20).mean()

print("\n---真实数据最后5行---")
print(df.tail())

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

plt.figure(figsize=(10, 6))
plt.plot(df.index, df['Close'], label='收盘价', color='black', alpha=0.5)
plt.plot(df.index, df['MA5'], label='5日均线', color='blue')
plt.plot(df.index, df['MA20'], label='20日均线', color='red')

plt.title("宁德时代 2025 年真实走势")
plt.xlabel("日期")
plt.ylabel("价格 (元)")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()