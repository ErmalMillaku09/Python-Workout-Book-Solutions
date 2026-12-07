
from datetime import datetime

PROVINCES = {
 'Chico': 50,
 'Groucho': 70,
 'Harpo': 50,
 'Zeppo': 40
}


def calculate_tax(amount, province, time):
    return amount + amount *(PROVINCES[province]/100) *(time/24)


BRACKETS = {

}

def calc_tax(income):
    if income<1000:
        return 0
    if 1000< income <=10000:
        return (income - 1000)*0.1
    if 10000< income < 20000:
        return 1000 + (income - 11000) *0.2
    if 20000 < income:
        return 3000 + (income - 21000) * 0.5
    else: return 0

def calc_tax2(income):
    if income <= 1000:
        return 0
    elif income <= 11000:
        return (income - 1000) * 0.1
    elif income <= 21000:
        return 1000 + (income - 11000) * 0.2
    else:
        return 3000 + (income - 21000) * 0.5
#
# print(calc_tax(900))
# print(calc_tax(5000))
# print(calc_tax(2000))
# print(calc_tax(60000))

def char_tester(strt):
    countspace = 0
    countdigit = 0
    countalpha = 0

    for i in strt:
        if i.isdigit():
            countdigit +=1
        elif i.isalpha():
            countalpha +=1
        elif i.isspace():
            countspace +=1
    return {
        'digits': countdigit,
        'alphanumerics': countalpha,
        'spaces': countspace
    }

def dict_from_keys(strg, somefunc):
    return {i: somefunc(i) for i in strg}


print(dict_from_keys('abcd', lambda x: ord(x) % 10))