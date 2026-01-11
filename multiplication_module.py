import  basic_functions
def multiplication_module():
    lst = []
    lst = basic_functions.number_lister(10)
    try:
        lst = basic_functions.strlist_to_intlist(lst)
    except ValueError:
        return 'Error from your side'
    result = 1
    for i in lst:
        result = result*i

    lst.reverse()
    building_result = '×'.join(map(str, lst))
    readyresult = f"{building_result} = {result}"
    return readyresult