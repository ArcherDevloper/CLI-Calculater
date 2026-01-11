import basic_functions
def division_module():
    lst = []
    lst = basic_functions.number_lister(10)
    try:
        lst = basic_functions.strlist_to_intlist(lst)
    except ValueError:
        return 'Your inputs returned an error.'
    lst.reverse()
    result = 1
    loops = 0
    for i in lst:
        loops += 1
        if loops == 1:
            result = i / result
        else:
            result = result / i
    building_result = '÷'.join(map(str, lst))
    readyresult = f"{building_result} = {result}"
    return readyresult