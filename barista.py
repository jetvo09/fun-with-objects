class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price
class Order: 
    def __init__(self, receipt):
        self.receipt = [MenuItem]
    def add_item(item): 
        MenutItem.append(item)
    def calculate_taxes():
        for price in receipt:
            price = int(price * 0.07)
            return price
    def calculate_total():
        for price in receipt:
            price = receipt([])
    def print_receipt():
        print()
def main():
   
   menu = [
       MenuItem("bagel", 3.00),
       MenuItem("burrito", 5.00),
       MenuItem("ramen", 1.50),
       MenuItem("gum", 0.50)
   ]
     
   order1 = Order([])
   order1.add_item(menu[1])
   order1.add_item(menu[1])
   order1.add_item(menu[3])

   total = order1.calculate_total()
   print("The total due is " + str(total))

   order1.print_receipt()
   

if __name__ == '__main__':
    main()
