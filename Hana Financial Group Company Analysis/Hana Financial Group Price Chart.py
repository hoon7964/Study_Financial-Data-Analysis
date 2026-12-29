Python 3.13.14 (tags/v3.13.14:fd17997, Jun 10 2026, 13:03:48) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> import yfinance as yf
... import matplotlib.pyplot as plt
... 
... ticker = "086790.KS"
... data = yf.download(ticker, period="1y")
... 
... plt.figure(figsize=(12, 6))
... plt.plot(data['Close'], label='Hana Financial Group', color='green')
... plt.title('Hana Financial Group Stock Price (Last 1 Year)')
... plt.xlabel('Date')
... plt.ylabel('Price (KRW)')
... plt.legend()
... plt.grid(True)
