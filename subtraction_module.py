import basic_functions
def subtraction_module():
    lst = []
    lst = basic_functions.number_lister(8)
    try:
        lst = basic_functions.strlist_to_intlist(lst)
    except ValueError:
        return 'You passed a str value instead on an int value, error.'
    lst.reverse()
    result = 0
    for i in lst:
        result -= i
    building_result = '-'.join(map(str, lst))
    readyresult = f"{building_result} = {result}"
    return readyresult