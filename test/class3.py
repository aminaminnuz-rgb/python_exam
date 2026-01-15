class Time:
    def __init__(self, hour,  minute, second):
        self.__hour = hour
        self.__minute = minute
        self.__second = second
        
    def display(self):
        return f"{self.__hour:02d}:{self.__minute:02d}:{self.__second:02d}"   

    def __add__(self, other):
        total_sec = self.__second + other.__second
        total_min = self.__minute + other.__minute + total_sec // 60
        total_hr = self.__hour + other.__second + total_min // 60

        second = total_sec % 60
        minute = total_min % 60
        hour = total_hr % 24

        return Time(hour, minute, second)
    
t1 = Time(2, 45, 60)
t2 = Time(3, 40, 15)

t3 = t1 + t2

print("Time 1:" ,t1.display())
print("Time 2", t2.display())
print("sum=",t3.display())



