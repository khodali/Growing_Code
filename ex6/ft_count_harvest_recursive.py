
def print_days(day_until_harvest_time, i):
   if day_until_harvest_time == 0:
       print("Harvest time!")
       return
   else:
       print("Day", i)
       print_days(day_until_harvest_time - 1, i + 1)

def ft_count_harvest_recursive():
    day_until_harvest_time = int(input("Days until harvest: "))
    i = 1
    print_days(day_until_harvest_time, i) 