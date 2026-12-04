import os


def transform_values(func, func2, dd):
    return {key: func(value) for key, value in dd.items() if(func2(key,value))}

d1 = {'a':1 ,'b':2 ,'c': 3}

d2 = transform_values(lambda x: x*4, lambda y,x: not x%2 and y not in 'aeiou', d1)
print(d2)


def passwd_to_dict(filepath):

    return {fields[0] : fields[2] for line in open(filepath)
            if len((fields := line.split(':')))>2

            }


def dir_to_dict(dirpath):
    return {filename: size for filename in os.listdir(dirpath)
            if os.path.isfile(path := os.path.join(dirpath, filename))
            if (size:= os.stat(path).st_size)>=0
            }

def supervocalic(filename):
    vowels = set('aeiou')


    return {supervocal for line in open(filename)
            for supervocal in line.split()
            # if all(char in supervocal.lower() for char in vowels)
            # or
            if vowels < set(supervocal.lower())
            }


def get_final_field(filename):
    return {line.split(':')[-1] for line in open(filename)}

def get_word_len(filename):
    return {len(word) for line in open(filename) for word in line.split()}

l1 = ['Fadil','Shehrije', 'Vjendita', 'Jetmira', 'Florian', 'Dhurata', 'Ermal']
def get_letters(ll):
    return {letter for individual in ll for letter in individual.lower()}

print(get_letters(l1))