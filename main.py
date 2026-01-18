class parrot:
    species="bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
        blu=parrot("Blue",10)
        woo=parrot("Woo",15)

        print("The first parrot's name is "+blu.name)
        print("The second parrot's name is "+woo.name)
        
        print("The first parrot's age is "+str(blu.age))
        print("The second parrot's age is "+str(woo.age))