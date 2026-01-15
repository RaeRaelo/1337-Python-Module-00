def ft_count_harvest_recursive():
    x = int(input("Days until harvest: "))
    n = 1

    def ft_counter(x, n):
        if (n == x):
            print("Day", n)
            print("Harvest time!")
            return
        else:
            print("Day", n)
            return (ft_counter(x, n + 1))
    ft_counter(x, n)
