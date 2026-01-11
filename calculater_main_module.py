import addition_module
import subtraction_module
import multiplication_module
import division_module
input("Welcome to the CLI calculater, currently we got 4 modules. \n Addition (a), Subtraction(s), Multiplication (m), divison(d) \n Press enter to continue")
while True:
    command = input("Type the corrosponding variable to access the modules:  ")
    command = command.lower()
    if command == 'a':
        result = addition_module.addition_module()
        print(result)
    elif command == 's':
        result = subtraction_module.subtraction_module()
        print(result)
    elif command == 'm':
        result = multiplication_module.multiplication_module()
        print(result)
    elif command == 'd':
        result = division_module.division_module()
        print(result)