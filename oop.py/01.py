class Mobile:
    def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model
        self.price = price

    def show(self):
        print(f"{self.brand} {self.model} :Rs{self.price}")


Mobile1 = Mobile("Sumsung","A15",45000)
Mobile2 = Mobile("iphone","13",150000)
Mobile3 = Mobile("vivo","02t",50000)

Mobile1.show()
Mobile2.show()
Mobile3.show()