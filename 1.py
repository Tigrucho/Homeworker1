print("Hello world!")
print()
print('test')

# однорядковий коментар

'''
три одинарні лапки
багаторядковий
коментар
тут можна писати будь-який текст і він буде проігнорований інтерпретатором
'''

# Ctrl + / -> comment или uncomment

print("Hello world!")
print('qqqqq')
print('test')

####
# # escape послідовності
# # \n -> перенесення на новий рядок
print("Hello\nworld")
# # \t -> табуляція -> 4 пробіли. (буває в консолі 2 або 8 пробіли)
print("Hello\n\tworld")
# # \ -> дзеркалювання, екранування – якщо необхідно службовий символ зробити друкованим
print("He\\llo\\n\\t\"world\"")
print("\\\\\\\\\\")

####    #
print("Hello World!", "Test info", "Demo text", sep=", ", end=" - ")
print("Hello World!")

