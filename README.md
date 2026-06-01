# Binance Futures Testnet Trading Bot

This project is a command-line trading bot developed using Python. It allows users to place BUY and SELL orders on Binance USDT-M Futures Testnet.

The application supports both MARKET and LIMIT orders and uses Binance Futures Testnet APIs for order execution.


* Place MARKET Orders
* Place LIMIT Orders
* BUY and SELL Support
* Command Line Interface (CLI)
* Input Validation
* Logging of Requests and Responses
* Error Handling

1. Clone the repository

```bash
git clone <repository-url>
cd tradingbot
```

2. Create a virtual environment

```bash
python -m venv venv
```

3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

4. Install dependencies

```bash
pip install -r requirements.txt
```


Create a `.env` file in the project root and add:

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

Use Binance Futures Testnet API credentials.

### Market Buy Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Market Sell Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

### Limit Buy Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

### Limit Sell Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
```


All order requests, responses, and errors are stored in:

```text
logs/trading_bot.log
```

## Author

Nayan Jain
