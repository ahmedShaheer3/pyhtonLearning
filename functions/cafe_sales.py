def fetch_sales_data():
    # Simulated sales data
    sales_data = {
        "total_sales": 1500,
        "total_orders": 75,
        "top_selling_item": "Cappuccino"
    }
    return sales_data
def summarize_data(data):
    summary = (
        f"Total Sales: {data['total_sales']}\n"
        f"Total Orders: {data['total_orders']}\n"
        f"Top Selling Item: {data['top_selling_item']}\n"
    )
    return summary

def generate_report():
    sales_data = fetch_sales_data()
    report = summarize_data(sales_data)
    print(report)

generate_report()