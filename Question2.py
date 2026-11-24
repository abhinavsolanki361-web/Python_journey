# Car class banao. Attributes: brand, model, speed.
# - accelerate(amount) speed badhaye.
# - brake(amount) speed ghataye.
# - show_speed() current speed print kare.


class Car:

    def __init__(self,brand,model,speed):
        self.brand=brand
        self.model=model
        self.speed=speed

    def accelerate(self,acc):
        self.speed += acc
        print(f"current speed:{self.speed}")

    def brk(self,acc):
        self.speed -= acc
        print(f"current speed:{self.speed}")

    def show_speed(self):
        print("current speed",self.speed)

c1=Car("BMW","MH4",250)

c1.accelerate(14)
c1.brk(123)
c1.show_speed()






