# overrriding

class Car:
    def horn(self):
        print("Sound of Car")

    def engine(self):
        print("Car has engine")

    def abs(self):
        print("Car has abs system")


class Nano(Car):
    def size(self):
        print("Car width height is diff")

    def bootSpace(self):
        print("Bootspace decreased..")
    
    def engine(self):
        print("Engine Power decresed")

    def abs(self):
        print("Car has abs system changed")


class SUV(Car):

    def engine(self):
        print("Engine Power incresed")

    def abs(self):
        print("Car has abs system updated")

suv = SUV()
suv.abs()
suv.engine()

nano = Nano()
nano.engine()
nano.abs()