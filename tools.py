CARS = [
    {"model": "Tucson", "color": "white", "price": 1_900_000, "currency": "EGP"},
    {"model": "Tucson", "color": "black", "price": 1_950_000, "currency": "EGP"},
    {"model": "Sportage", "color": "white", "price": 1_800_000, "currency": "EGP"},
    {"model": "Elantra", "color": "red", "price": 1_200_000, "currency": "EGP"},
    {"model": "Corolla", "color": "white", "price": 1_400_000, "currency": "EGP"},
]

BANK_RATES = {"NBE": 0.12, "CIB": 0.14, "Misr": 0.13}  

def search_stock(model, color):
    results = []
    for car in CARS:
        if car["model"] == model and car["color"] == color:
            results.append(car)
    return results



def calculate_installment(price, years, bank):  
    if bank not in BANK_RATES:
        raise ValueError("Bank not supported")
    rate = BANK_RATES[bank]
    total_amount = price * (1 + rate * years)
    monthly_installment = total_amount / (years * 12)
    monthly_installment = round(monthly_installment, 2)
    return monthly_installment

if __name__ == "__main__":
    print(search_stock("Tucson", "white"))
    print(calculate_installment(1_900_000, 5, "NBE"))