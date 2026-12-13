def ft_count_harvest_iterative():
    day_until_harvest_time = int(input("Days until harvest: "))
    for days in range(1, day_until_harvest_time + 1):
        print("Day", days)
    print("Harvest time!")
