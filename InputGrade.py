score = int(input("Enter your score:"))
if score >= 80:
    result = 'Grade A'
elif score >= 75:
    result = 'Grade B+'
elif score >= 70:
    result = 'Grade B'
elif score >= 65:
    result = 'Grade C+'
elif score >= 60:
    result = 'Grade C'
elif score >= 55:
    result = 'Grade D+'
elif score >= 50:
    result = 'Grade D'
else:
    result = 'Grade F'
print(result)