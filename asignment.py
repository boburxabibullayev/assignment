def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 4:
        raise ValueError("amount must be from 1 to 4")
    return amount


def sell(stock, part, amount):
    left = stock[part]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[part] = left - amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'part: amount'")
    part_text, amount_text = line.split(":")
    part = part_text.strip().lower()
    amount = read_amount(amount_text)
    sell(stock, part, amount)
    sale_record = (part, amount)
    return sale_record


stock = {"filter": 3, "bulb": 3, "wiper": 2, "mirror": 2}
sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break

    try:
        sale_record = handle_line(stock, line)
        part, amount = sale_record
        sold[part] = sold.get(part, 0) + amount
        accepted += 1
        print(f"{line} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown part {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if not sold:
    print("Sold: none")
else:
    print("Sold:")
    for part, count in sold.items():
        print(f"  {part}: {count}")
    best_seller = max(sold, key=sold.get)
    print(f"Best seller: {best_seller} ({sold[best_seller]} pieces)")

out_of_stock = [part for part, left in stock.items() if left == 0]
if out_of_stock:
    print(f"Out of stock: {', '.join(out_of_stock)}")
else:
    print("Out of stock: none")

