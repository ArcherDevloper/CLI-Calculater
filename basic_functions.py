def input_check(lst):
    nums = 0
    for i in lst:
        nums += 1
    return nums


def strlist_to_intlist(lst):
    for x in lst:
        xint = int(x)
        lst.remove(x)
        lst.insert(0, xint)
    return lst


def number_lister(len):
    lst = []
    for i in range(len):
        if i == 0:
            print("tip: Type 'end' to apply all the values")
            lst.append(input(f"Type the numbers you want to perform the optation on(maximum {len}):  "))
            print('applied') if 'end' in lst else print(lst)
        else:
            print("tip: Type 'end' to apply all the values")
            lst.append(input("Type the numbers you want to perform the opration on:  "))
            print('applied') if 'end' in lst else print(lst)
        if lst.count('end') >= 1 or lst.count('END') >= 1 or lst.count(
                'End') >= 1:  # breaking the loop if user said end.
            lst.remove('end')
            break
        else:
            continue
    return lst
