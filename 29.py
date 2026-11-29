def add_numbers(somestr):
    unfileterd = somestr.split()

    return sum(map(int, filter(str.isdigit, unfileterd)))

def add_numbers2(somestr):
    return sum(numbers
               for numbers in somestr.split()
               if numbers.isdigit())

# print(add_numbers('10 abc 20 de44 30 55fg 40'))

def get_long_lines(filename):
    def is_long_has_vow(s):
        return len(s) > 20 and any(char in 'aeiou' for char in s)

    with open(filename, 'r') as infile:
        return list(filter(is_long_has_vow, infile))

def get_long_lines2(filename):
    with open(filename, 'r') as infile:
        lines = [line for line in infile
                 if len(line) > 20 and any(char in 'aeiou' for char in line)
                 ]
    return lines

# print(get_long_lines2('etc/sample.txt'))

def get_new_area(somelist):
    def add_digit(phonestr):
        phone = list(phonestr)
        phone[2] = str(int(phone[2]) + 1)
        return ''.join(phone)

    filtered =  list(map(add_digit, (phone for phone in somelist if 0 < int(phone[4]) < 5)))

    return filtered

def get_new_area2(somelist):

    return [
        ''.join(phone[:2] + str(int(phone[2]) + 1) + phone[3:])
    for phone in somelist
    if 0 < int(phone[4]) < 5 ]

#
# print(get_new_area2(['123-456-7890', '123-333-4444', '123-777-8888']))




people = [{'name': 'John' , 'age': 17},
             {'name': 'Jane' , 'age': 18},
             {'name': 'Jimmy' , 'age': 19},
             {'name': 'Janet' , 'age': 19},
             {'name': 'Jack' , 'age': 21}]


new_people = [{'name': person['name'], 'age' : person['age'], 'months' : person['age'] * 12 } for person in people if person['age']<=20]

#
# print(new_people)


print([1,2,3] + [4,5,6])