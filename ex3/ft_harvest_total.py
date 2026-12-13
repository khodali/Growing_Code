def  ft_harvest_total():
    total = int()
    for i in range(1, 4):
        day = int(input(f"Day {i} harvest: "))
        total += day
    print(f"Total harvest: {total}")