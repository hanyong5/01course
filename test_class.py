# car = "소나타"
# speed = 0


# def accel(speed):
#     return speed + 10

# Car_speed = accel(speed)
# print(car,Car_speed)


class Car:
    def __init__(self,name,speed,color):
        self.name = name
        self.speed = speed
        self.color = color

    def aceel(self):
        self.speed = self.speed + 20

car1 = Car("소나타",10,"blue")
car2 = Car("그랜저",20,"red")
car3 = Car("GV",30,"pink")

print(car1) #<__main__.Car object at 0x000001FCF4EC67B0>
print(car2)

car1.aceel()
car2.aceel()
car3.aceel()
print(car1.name,car1.speed,car1.color)
print(car2.name,car2.speed,car2.color)
print(car3.name,car3.speed,car3.color)

print(f"자동차의 이름은 {car1.name} 이고 초기 속도는 {car1.speed}, 색상은 {car1.color}")

print("=" * 20)

class Car1:

    wheels = 4
    
    def __init__(self,name):
        self.name = name
        self.speed = 0

    #method
    def accel(self):
        # self.speed = self.speed + 10
        self.speed += 10

    def brake(self):
        self.speed = max(0, self.speed - 10)

    def stop(self):
        self.speed = 0

    def show_status(self):
        print(self.name,self.speed)
        


car100 = Car1("소나타")
car100.accel() #10
car100.accel() #20
car100.accel() #30
car100.brake()  #30 - 10 = 20
car100.stop()
print(car100.name, car100.speed)


car101 = Car1("그랜져")
car101.accel()
car101.accel()
car101.stop()
# print(car101.name,car101.speed)
car101.show_status()

print("=" * 30)

class Car2:
    def drive(self):
        print("자동차가 주행합니다.")


class Electronic(Car2):
    def charge(self):
        print("배터리를 충전합니다.")

car102 = Car2()
car102.drive()

print("=" * 30)

car103 = Electronic()
car103.drive()
car103.charge()
