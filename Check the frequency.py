
test_dict = {
    'Codingal': 3,
    'is': 2,
    'best': 2,
    'for': 2,
    'Coding': 1
}


print("Test Dictionary:", test_dict)


value = 2


count = list(test_dict.values()).count(value)

print("Frequency of", value, "is:", count)