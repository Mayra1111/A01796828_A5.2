# pylint: disable=invalid-name
"""Compute total sales from a product catalogue and sales record."""

import json
import sys
import time


def load_json_file(file_path):
    """Load and parse a JSON file, returning the parsed data."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)
    except json.JSONDecodeError as err:
        print(f"Error: File '{file_path}' contains invalid JSON: {err}")
        sys.exit(1)
    return data


def build_price_catalogue(products):
    """Build a dictionary mapping product title to price."""
    catalogue = {}
    for item in products:
        try:
            title = item.get("title")
            price = item.get("price")
            if title is None or price is None:
                print(f"Warning: Skipping product with missing "
                      f"title or price: {item}")
                continue
            if not isinstance(price, (int, float)):
                print(f"Warning: Invalid price for '{title}': {price}")
                continue
            catalogue[title] = float(price)
        except (TypeError, AttributeError) as err:
            print(f"Warning: Invalid product entry: {item} - {err}")
    return catalogue


def compute_total_sales(sales, catalogue):
    """Compute the total cost of all sales using the price catalogue."""
    total = 0.0
    for record in sales:
        try:
            product = record.get("Product")
            quantity = record.get("Quantity")

            if product is None or quantity is None:
                print(f"Warning: Skipping sale with missing "
                      f"product or quantity: {record}")
                continue

            if not isinstance(quantity, (int, float)):
                print(f"Warning: Invalid quantity for "
                      f"'{product}': {quantity}")
                continue

            if product not in catalogue:
                print(f"Warning: Product '{product}' not found "
                      f"in price catalogue. Skipping.")
                continue

            cost = catalogue[product] * quantity
            total += cost

        except (TypeError, AttributeError) as err:
            print(f"Warning: Invalid sale record: {record} - {err}")
    return total


def main():
    """Main function to compute sales totals."""
    if len(sys.argv) != 3:
        print("Usage: python computeSales.py "
              "priceCatalogue.json salesRecord.json")
        sys.exit(1)

    catalogue_file = sys.argv[1]
    sales_file = sys.argv[2]

    start_time = time.time()

    products = load_json_file(catalogue_file)
    sales = load_json_file(sales_file)

    catalogue = build_price_catalogue(products)
    total = compute_total_sales(sales, catalogue)

    elapsed_time = time.time() - start_time

    result_lines = []
    result_lines.append("=" * 50)
    result_lines.append("         SALES RESULTS REPORT")
    result_lines.append("=" * 50)
    result_lines.append(f"  Catalogue file : {catalogue_file}")
    result_lines.append(f"  Sales file     : {sales_file}")
    result_lines.append("-" * 50)
    result_lines.append(f"  TOTAL SALES    : ${total:,.2f}")
    result_lines.append("-" * 50)
    result_lines.append(f"  Time elapsed   : {elapsed_time:.6f} seconds")
    result_lines.append("=" * 50)

    output = "\n".join(result_lines)
    print(output)

    try:
        with open("SalesResults.txt", 'w', encoding='utf-8') as file:
            file.write(output + "\n")
        print("\nResults saved to SalesResults.txt")
    except IOError as err:
        print(f"Error: Could not write results file: {err}")


if __name__ == "__main__":
    main()
