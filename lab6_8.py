##Define a class Time with attributes hours, minutes, and seconds. Overload
##the == operator to compare two Time objects for equality. Implement the
##__eq__() method and test it by comparing two Time instances.

class Time:
    def __init__(self,hours,minutes,seconds):
        self.hours=hours
        self.minutes=minutes
        self.seconds=seconds

    def __eq__(self,other):
        return (self.hours==other.hours and
                self.minutes==other.minutes and
                self.seconds==other.seconds)

    def __str__(self):
        return f"{self.hours:02d}:{self.minutes}:{self.seconds}"

time1=Time(4,56,45)
time2=Time(3,30,30)
time3=Time(4,56,45)
print(f"Time1:{time1}")
print(f"Time2:{time2}")
print(f"Time3:{time3}")
print("Time1=Time2",time1==time2)
print("Time1=Time3",time1==time3)



