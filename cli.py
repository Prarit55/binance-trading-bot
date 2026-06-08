import os
import typer
import questionary
from dotenv import load_dotenv
from bot.logging_config import logger
from bot.client import BinanceFuturesClient
from bot.validators import OrderValidator
from bot.orders import OrderManager

load_dotenv()
app = typer.Typer(help="Binance Futures Testnet Quick-Order Bot CLI")

def get_interactive_inputs():
    """Fallback interactive guide if flags aren't passed."""
    typer.secho("\n--- Interactive Order Wizard ---", fg=typer.colors.CYAN, bold=True)
    symbol = questionary.text("Enter Trading Pair (e.g., BTCUSDT):", default="BTCUSDT").ask()
    side = questionary.select("Select Order Side:", choices=["BUY", "SELL"]).ask()
    order_type = questionary.select("Select Order Type:", choices=["MARKET", "LIMIT"]).ask()
    quantity = questionary.text("Enter Quantity:").ask()
    
    price = None
    if order_type == "LIMIT":
        price = questionary.text("Enter Limit Price:").ask()
        
    return symbol, side, order_type, quantity, price

@app.command()
def execute(
    symbol: str = typer.Option(None, help="The crypto pair ticker asset"),
    side: str = typer.Option(None, help="BUY or SELL"),
    order_type: str = typer.Option(None, "--type", help="MARKET or LIMIT"),
    quantity: float = typer.Option(None, help="Order asset size amount"),
    price: float = typer.Option(None, help="Execution price targeted for Limit entries")
):
    # Route to interactive wizard if values are missing
    if not all([symbol, side, order_type, quantity]):
        symbol, side, order_type, quantity, price = get_interactive_inputs()

    # Data Validation Phase
    try:
        raw_input = {
            "symbol": symbol,
            "side": side,
            "order_type": order_type,
            "quantity": float(quantity) if quantity else 0.0,
            "price": float(price) if price else None
        }
        validated = OrderValidator(**raw_input).model_dump()
    except Exception as err:
        typer.secho(f"\n Validation Error: {err}", fg=typer.colors.RED, bold=True)
        return

    # Execution Phase
    try:
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        

# CRITICAL: Both must be stripped of hidden terminal padding
        api_key = api_key.strip() if api_key else None
        api_secret = api_secret.strip() if api_secret else None

        

# TEMP DEBUG - remove after fix
        print(f"KEY: '{api_key}'")
        print(f"KEY LENGTH: {len(api_key)}")
        print(f"SECRET LENGTH: {len(api_secret)}")

        client = BinanceFuturesClient(api_key, api_secret)
        manager = OrderManager(client)
        
        typer.echo("\n Dispatching order payload to testnet...")
        response = manager.place_order(validated)
        
        # Display Summary Output
        typer.secho("\n   Order Placement Successful!", fg=typer.colors.GREEN, bold=True)
        print("-" * 50)
        print(f"Order ID     : {response.get('orderId')}")
        print(f"Status       : {response.get('status')}")
        print(f"Executed Qty : {response.get('executedQty')}")
        print(f"Avg Price    : {response.get('avgPrice', 'N/A')} USDT")
        print("-" * 50)

    except Exception as exc:
        typer.secho(f"\n❌ Order Placement Failed.", fg=typer.colors.RED, bold=True)
        typer.echo(f"Reason: {exc}")

if __name__ == "__main__":
    app()