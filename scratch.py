def join_numbers(n):
    return ','.join(str(number) for number in n
                    if number <=10)


n = list(range(1,100))



def hex_sum(ll):
    return sum(int(x,16) for x in ll)


def reverse_order(filename, filename2):
    with open(filename,'r') as infile, open(filename2, 'w') as outfile:
        reversed_lines = [' '.join(line.split()[::-1]) for line in infile]
        outfile.write('\n'.join(reversed_lines))

all_places = {'USA': ['Philadelphia', 'New York', 'Cleveland', 'San Jose',
'San Francisco'],
'China': ['Beijing', 'Shanghai', 'Guangzhou'],
'UK': ['London'],
'India': ['Hyderabad']}

cities = [one_city for one_country, all_cities in all_places.items() for one_city in all_cities]
citi2 = [(one_city, one_country) for one_country, all_cities in all_places.items() for one_city in all_cities ]

nums = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

flat = [num for list in nums for num in list]


flat2 = [num for list in nums for num in list if num>4]


students = {
    'John': [85, 90, 78],
    'Sarah': [92, 88, 95],
    'Mike': [70, 75, 80]
}

student_grade = [(student, grade) for student in students for grade in students[student]]
student_grade2 = [(student, grade) for student in students for grade in students[student] if grade>85]


departments = {
    'IT': {
        'John': ['Python', 'C++'],
        'Sarah': ['Java', 'Python']
    },
    'Finance': {
        'Mike': ['Accounting', 'Excel']
    }
}



department_inf = [(department, name, lang) for department in departments for name in departments[department]
                  for lang in departments[department][name]]


company = {
    'IT': {
        'John': {'Python': 5, 'C++': 3},
        'Sarah': {'Java': 4, 'Python': 2}
    },
    'Finance': {
        'Mike': {'Excel': 5, 'SQL': 2},
        'Anna': {'Excel': 4}
    }
}

skills_list = [(department, name, lang, proef) for department in company for name in company[department]
               for lang, proef in company[department][name].items()]

high_skill_list = [(department, name, lang, proef) for department in company for name in company[department]
               for lang, proef in company[department][name].items() if proef>=4]


skill_names= [skill for department in company for name in company[department] for skill in company[department][name]]

data = {
    'John': [10, 20, 30, 40],
    'Sarah': [15, 25, 35],
    'Mike': [5, 15, 25, 35]
}

name_squared = [(name, x*x) for name in data for x in data[name]]
name_squared2 = [(name, x*x) for name in data for x in data[name] if x > 20]


exec_3 = {name:[x for x in data[name] if x > 20] for name in data}

countries = {
    'USA': 331,
    'China': 1412,
    'India': 1380,
    'Germany': 83,
    'UK': 67
}

l1 = [(country, code)for country, code in countries.items()]

students = {
    'John': ['Math', 'Physics', 'Chemistry'],
    'Sarah': ['Biology', 'Math'],
    'Mike': ['Physics', 'Computer Science']
}

l2 = [(student, subject) for student, subject_list in students.items() for subject in subject_list]

products = {
    'Laptop': [800, 1000, 1200],
    'Phone': [500, 700],
    'Tablet': [300, 450]
}

l3 = [(product, price) for product, all_prices in products.items() for price in all_prices if price > 500]

company2 = {
    'IT': {
        'John': 5000,
        'Sarah': 6000
    },
    'HR': {
        'Mike': 4000,
        'Anna': 4500
    }
}
l4 = [(all_departments, name, salary) for all_departments, all_data in company2.items()
      for name, salary in all_data.items() ]
schools = {
    'School A': {
        'Grade 7': ['John', 'Sarah'],
        'Grade 8': ['Mike', 'Anna']
    },
    'School B': {
        'Grade 7': ['David', 'Emma'],
        'Grade 9': ['Alex']
    }
}
l5 = [(all_schools, grade, name) for all_schools, all_data in schools.items() for grade, names in all_data.items()
      for name in names]


data = {
    'A': [1, 2, 3],
    'B': [4, 5],
    'C': [6, 7, 8]
}

l6 = [(letter, number) for letter in data for number in data[letter] if not number %2]
l7 = [num*10 for  num_lists in data.values() for num in num_lists]
l8 = {letter:sum(ll) for letter, ll in data.items()}

print(l8)