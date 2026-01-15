def ft_count_harvest_iterative():
    x = int(input("Days until harvest: "))
    n = 0
    for n in range(1, x + 1):
        print("Day", n)
    if (n == x):
        print("Harvest time!")
