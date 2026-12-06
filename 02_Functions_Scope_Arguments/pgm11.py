def calculate_gst(amount, rate):
    return amount * rate / 100
 
def make_bill(products):
    bill = []
    subtotal = 0
 
    for name, price, rate in products:
        gst = calculate_gst(price, rate)
        total = price + gst
        bill.append((name, rate, total))
        subtotal = subtotal + price
 
    print("Number of products:", len(products))
    print("Subtotal: Rs.", subtotal)
    print("\nProducts sorted by GST rate:")
    bill.sort(key=lambda item: item[1])
 
    for name, rate, total in bill:
        print(name, "- GST:", rate, "% - Total: Rs.", round(total, 2))
 
products = [
    ("Book", 200, 5),
    ("Bag", 800, 12),
    ("Pen", 50, 18)
]
make_bill(products)
