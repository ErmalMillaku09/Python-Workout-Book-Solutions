def flatten(ll):
    return [y for x in ll for y in x]

def flatten_odd_ints(ll):
    def is_safe_int(l):
            try: return int(l)
            except (ValueError, TypeError):
                return None

    return [int(y) for x in ll for y in x if is_safe_int(y) if int(y) % 2 ]
data = [
    [1, 2, 3, 4],
    ['5', 'hello', '6', '7'],
    [8, 9, '10', 'eleven'],
    [12.5, 13, '14.5', '15'],
    [None, True, False, '17'],
    [19, 20], ['21', '22'], ['abc', 23]
]


family = {'Dita':['Aula', 'Dili'], 'Flori':['Dua', 'Era'], 'Lata':['Akili','Andrra']}

family2 = {
    'Dita': [
        {'name': 'Aula', 'age': 2},
        {'name': 'Dili', 'age': 7}
    ],
    'Flori': [
        {'name': 'Dua', 'age': 2},
        {'name': 'Era', 'age': 0}
    ],
    'Lata': [
        {'name': 'Akili', 'age': 5},
        {'name': 'Andrra', 'age': 2}
    ]
}

grandchildren = [c for p, lc in family.items() for c in lc]

grandchildren2 = sorted(([(child['name'], child['age']) for parent, childlist in family2.items() for child in childlist]), reverse=True, key= lambda x:x[1])


print(grandchildren2)