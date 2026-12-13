def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "packets":
        print("Tomato seeds: ", quantity, unit, "available")
    elif unit == "grams":
        print("Carrot seeds: ", quantity, unit, "total")
    elif unit == "area":
        print("Lettuce seeds: covers", quantity, "square meters")
    else:
        print("Unknown unit type")