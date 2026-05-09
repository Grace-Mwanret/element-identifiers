first_element = 'Hydrogen(H) - Reactive non metal'
second_element = 'Helium(He) - Noble gas'
third_element = 'Lithium(Li) - Alkali metal'

fourth_element = 'Beryllium(Be) - Alkaline earth metal'
fifth_element = 'Boron(B) - Metalloid'
user_input = input('Enter an atomic number: ')
if user_input == '1':
    print(first_element)
elif user_input == '2':
    print(second_element)
elif user_input == '3':
    print(third_element)
elif user_input == '4':
    print(fourth_element)
elif user_input == '5':
    print(fifth_element)
else:
    print('Invalid input')