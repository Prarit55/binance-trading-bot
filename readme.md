# Binance Futures Testnet Trading Bot

A lightweight CLI-based trading bot for placing Market and Limit orders on Binance Futures Testnet (USDT-M). Built with Python 3, Typer, and direct REST API calls.

---

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance API client (signing, requests)
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Pydantic input validation
│   └── logging_config.py  # Structured logging (console + file)
├── logs/
│   └── trading_bot.log    # Auto-generated on first run
├── cli.py                 # CLI entry point
├── .env                   # API credentials (not committed)
├── .env.example           # Template for credentials
├── requirements.txt
└── README.md
```

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/trading-bot.git
cd trading-bot
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API credentials

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and paste your Binance Futures Testnet credentials:

```env
BINANCE_API_KEY=your_actual_testnet_api_key
BINANCE_API_SECRET=your_actual_testnet_api_secret
```

> **Get testnet credentials:** Register at [https://testnet.binancefuture.com](https://testnet.binancefuture.com) → Login → API Key section → Generate new key pair.

### 5. Create the logs directory

```bash
mkdir logs
```

---

## How to Run

### Interactive Mode (recommended)

Run without flags to launch the step-by-step order wizard:

```bash
python cli.py
```

Example session:

```
--- Interactive Order Wizard ---
? Enter Trading Pair (e.g., BTCUSDT): BTCUSDT
? Select Order Side: BUY
? Select Order Type: MARKET
? Enter Quantity: 0.001

 Dispatching order payload to testnet...

   Order Placement Successful!
--------------------------------------------------
Order ID     : 14508379242
Status       : FILLED
Executed Qty : 0.001
Avg Price    : 103520.30 USDT
--------------------------------------------------
```

### CLI Flag Mode

Pass all parameters directly as flags:

```bash
# Market order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# Limit order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 110000
```

### Help

```bash
python cli.py --help
```

---

## Run Examples

| Command | Description |
|---|---|
| `python cli.py` | Launch interactive wizard |
| `python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001` | Place a market buy |
| `python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 110000` | Place a limit sell |

---

## Output Format

On success:

```
   Order Placement Successful!
--------------------------------------------------
Order ID     : 14508379242
Status       : FILLED
Executed Qty : 0.001
Avg Price    : 103520.30 USDT
--------------------------------------------------
```

On failure:

```
❌ Order Placement Failed.
Reason: 400 Client Error — Margin is insufficient.
```

---

## Logging

All API requests, responses, and errors are logged to `logs/trading_bot.log` with timestamps.

Example log output:

```
2025-06-08 14:32:01 | INFO  | Executing order submission structure for BTCUSDT
2025-06-08 14:32:01 | INFO  | Sending POST request to /fapi/v1/order with params: ['symbol', 'side', 'type', 'quantity', 'timestamp']
2025-06-08 14:32:02 | INFO  | Order placed successfully: orderId=14508379242, status=FILLED
```

Log files from a sample MARKET and LIMIT order run are included in the `logs/` directory.

---

## Validation

The bot validates all inputs before sending to the API:

| Field | Rule |
|---|---|
| `symbol` | Uppercase, non-empty string |
| `side` | Must be `BUY` or `SELL` |
| `order_type` | Must be `MARKET` or `LIMIT` |
| `quantity` | Must be a positive number |
| `price` | Required and positive when `order_type` is `LIMIT` |

Invalid inputs are caught before any API call is made and displayed with a clear error message.

---

## Assumptions

- All orders use **USDT-M Futures** on the Binance Futures Testnet only. No mainnet trading.
- LIMIT orders use `timeInForce: GTC` (Good Till Cancelled) as required by Binance Futures API.
- Testnet account must have sufficient USDT margin. Use the testnet faucet on the dashboard to top up.
- The bot does not manage open positions or cancel existing orders — order placement only.
- Timestamp synchronization uses local system time (`time.time() * 1000`). Ensure system clock is accurate.

---

## Requirements

See `requirements.txt`. Key dependencies:

```
typer
questionary
requests
pydantic
python-dotenv
```

---

## Bonus Features Implemented

- **Enhanced CLI UX** — interactive order wizard using `questionary` with select menus and input prompts, activates automatically when flags are not provided.

---

## Security Note

Never commit your `.env` file. It is listed in `.gitignore`. Use `.env.example` as a template for other users.