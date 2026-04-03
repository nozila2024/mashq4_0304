#11-misol
roy = [-2, -1, 0, 2, 4, 5, 7]
print(roy)

roy2 = list(filter(lambda el: el > 0, roy))
print(roy2)

#12-misol
roy = [-5, -4, -3, -2, -1, 0]
print(roy)

roy2 = list(filter(lambda el: el < 0 and el % 2 != 0, roy))
print(roy2)

#13-misol
roy = [-5, 1, 5, 10, 15, 20]
print(roy)

roy2 = list(filter(lambda el: 0 < el < 10, roy))
print(roy2)

#14-misol
roy = [2, 5, 8, 10]
print(roy)

roy2 = list(filter(lambda el: el * el < 50, roy))
print(roy2)

#15-misol
roy = [15, 23, 35, 42, 55]
print(roy)

roy2 = list(filter(lambda el: el % 10 == 5, roy))
print(roy2)

#16-misol
roy = ["apple", "banana", "kiwi", "strawberry"]
print(roy)

roy2 = list(filter(lambda el: len(el) > 5, roy))
print(roy2)

#17-misol
roy = ["apple", "pear", "grape", "plum"]
print(roy)

roy2 = list(filter(lambda el: el[0] == "a", roy))
print(roy2)

#18-misol
roy = ["Ali", "vali", "Sardor", "john"]
print(roy)

roy2 = list(filter(lambda x: x[0].isupper(), roy))
print(roy2)

#19-misol
roy = ["123", "abc", "456", "78a"]
print(roy)

roy2 = list(filter(lambda x: x.isdigit(), roy))
print(roy2)

#20-misol
roy = ["", "hello", "", "world"]
print(roy)

roy2 = list(filter(lambda el: el != "", roy))
print(roy2)
