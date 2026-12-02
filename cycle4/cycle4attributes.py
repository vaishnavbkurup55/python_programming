class Time:
    def __init__(self, hour=0, minute=0, second=0):
        self.__hour = hour
        self.__minute = minute
        self.__second = second

    def __add__(self, other):
        if isinstance(other, Time):
            total_seconds = self.__second + other.__second
            extra_minutes, final_seconds = divmod(total_seconds, 60)

            total_minutes = self.__minute + other.__minute + extra_minutes
            extra_hours, final_minutes = divmod(total_minutes, 60)

            final_hours = self.__hour + other.__hour + extra_hours

            return Time(final_hours, final_minutes, final_seconds)
        return NotImplemented

    def __str__(self):
        return f"{self.__hour:02d}:{self.__minute:02d}:{self.__second:02d}"


print("--- Enter Time 1 ---")
h1 = int(input("Hours: "))
m1 = int(input("Minutes: "))
s1 = int(input("Seconds: "))
time1 = Time(h1, m1, s1)

print("\n--- Enter Time 2 ---")
h2 = int(input("Hours: "))
m2 = int(input("Minutes: "))
s2 = int(input("Seconds: "))
time2 = Time(h2, m2, s2)

sum_time = time1 + time2

print(f"\nTime 1   : {time1}")
print(f"Time 2   : {time2}")
print(f"Sum Time : {sum_time}")
