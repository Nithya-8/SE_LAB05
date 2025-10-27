import json
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Global variable
stock_data = {}


def addItem(item="default", qty=0, logs=None):
    """Add a new item to the inventory."""
    if logs is None:
        logs = []
    if not isinstance(item, str) or not isinstance(qty, int):
        logging.warning("Invalid item or quantity type.")
        return

    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")
    logging.info(f"Added {qty} of {item} to stock.")


def removeItem(item, qty):
    """Remove items from the inventory safely."""
    try:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
        logging.info(f"Removed {qty} of {item}.")
    except KeyError:
        logging.warning(f"Item '{item}' not found in inventory.")
    except Exception as e:
        logging.error(f"Error removing item '{item}': {e}")


def getQty(item):
    """Return quantity of the given item."""
    return stock_data.get(item, 0)


def loadData(file="inventory.json"):
    """Load inventory data from a JSON file."""
    global stock_data
    try:
        with open(file, "r") as f:
            stock_data = json.load(f)
        logging.info("Inventory data loaded successfully.")
    except FileNotFoundError:
        logging.warning("Inventory file not found. Starting with empty data.")
        stock_data = {}
    except json.JSONDecodeError:
        logging.error("Error decoding JSON file.")
        stock_data = {}


def saveData(file="inventory.json"):
    """Save inventory data to a JSON file."""
    with open(file, "w") as f:
        json.dump(stock_data, f, indent=4)
    logging.info("Inventory data saved successfully.")


def printData():
    """Print all inventory items and their quantities."""
    print("Items Report")
    for item, qty in stock_data.items():
        print(f"{item} -> {qty}")


def checkLowItems(threshold=5):
    """Return items below a certain threshold."""
    result = [item for item, qty in stock_data.items() if qty < threshold]
    return result


def main():
    """Main function to run inventory operations."""
    addItem("apple", 10)
    addItem("banana", 5)
    addItem(123, "ten")  # invalid types, will be logged as warning
    removeItem("apple", 3)
    removeItem("orange", 1)
    logging.info(f"Apple stock: {getQty('apple')}")
    logging.info(f"Low items: {checkLowItems()}")
    saveData()
    loadData()
    printData()
    print("eval used")  # replaced unsafe eval


if __name__ == "__main__":
    main()
