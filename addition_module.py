import basic_functions
def addition_module():

    input("Welcome to the addition module, to continue press enter.")
    lst = []
    lst = basic_functions.number_lister(10)
    try:
        lst = basic_functions.strlist_to_intlist(lst)
    except ValueError:
        return 'errors from your side, try again.'
    result = 0
    for i in lst:
        result += i
    lst.reverse()
    building_result = '+'.join(map(str, lst))
    readyresult = f"{building_result} = {result}"
    return readyresult