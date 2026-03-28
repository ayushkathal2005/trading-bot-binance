import logging
from flask import Flask, render_template, request, jsonify

from bot.logging_config import setup_logging
from bot.validators import validate_inputs
from bot.client import BinanceClient
from bot.orders import create_order

setup_logging()
logger = logging.getLogger(__name__)

app = Flask(__name__, template_folder="../templates", static_folder="../static")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/order", methods=["POST"])
def place_order():
    """Handle order submission from the UI."""
    try:
        data = request.json
        symbol = data.get("symbol", "").upper().strip()
        side = data.get("side", "").upper().strip()
        order_type = data.get("order_type", "").upper().strip()
        quantity = float(data.get("quantity", 0))
        price = data.get("price")
        if price is not None and price != "":
            price = float(price)
        else:
            price = None

        validate_inputs(side, order_type, quantity, price)

        client = BinanceClient()
        response = create_order(client, symbol, side, order_type, quantity, price)

        return jsonify({
            "success": True,
            "order": {
                "symbol": response.get("symbol"),
                "side": response.get("side"),
                "type": response.get("type"),
                "orderId": response.get("orderId"),
                "status": response.get("status"),
                "executedQty": response.get("executedQty"),
                "price": response.get("price", "N/A"),
            }
        })

    except ValueError as e:
        logger.error("Validation error: %s", e)
        return jsonify({"success": False, "error": str(e)}), 400

    except Exception as e:
        logger.error("Order failed: %s", e)
        return jsonify({"success": False, "error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
