import os
from collections import defaultdict, Counter
from pathlib import Path
import re

from test import pig_latin
def ptranslator(filename):
    with open(filename, 'r') as infile:
        return ' '.join([pig_latin(word) for record in infile for word in record.split()])
#
# print(ptranslator('./etc/sample.txt'))

def pfunc(filename, func):
    return ' '.join(func(word) for record in open(filename,'r') for word in record.split())

company2 = [
    {
        'John': 5000,
        'Sarah': 6000
    },
    {
        'Mike': 4000,
        'Anna': 4500
    }
    ]

def dict_tuple(ll):
    return [(key, value) for dic in ll for key, value in dic.items()]

ld = [{
    'name': 'John',
    'hobbies': {'Painting', 'Running', 'Skiing'}
},
{
    'name': 'Sarah',
    'hobbies': {'Painting', 'Cycling', 'Skiing', 'Gaming', 'Running'}
},
{
    'name': 'Don',
    'hobbies': {'Painting', 'Running', 'Skiing', 'Gaming', 'Shooting'}
}
]


def most_common_hobbies(dictlist):
    def find_common(hobbylist):
        temp = defaultdict(int)
        for hobbies in hobbylist:
            for i in hobbies:
                temp[i] += 1

        temp = sorted(temp.items(), key = lambda x: x[1], reverse=True)

        top3 = [name for name, num in temp[:3]]
        return top3



    hobbylist = [dic['hobbies'] for dic in dictlist]
    return find_common(hobbylist)


# print(most_common_hobbies(ld))

data = {
    'John': 25,
    'Sarah': 30,
    'Mike': 42,
    'Anna': 18,
    'David': 55
}

data2 = {
   v:k for k,v in data.items()
}

# print(data2)

sample = 'this is an easy test'

dd = {word: sum(char in 'aeiouAEIOU' for char in word)
        for word in sample.split()

      }

def file_size_dict(pathname):
    temp = {
        filename :  os.stat(os.path.join(pathname,filename)).st_size for filename in os.listdir(pathname)

    }
    return temp

# f = file_size_dict('./etc')

def conf_to_dict(filename):

    temp = {
        key.strip(): value.strip()
        for line in open(filename)
        if '=' in line
        for key, sep, value in [line.partition('=')]
    }
    return temp

tt = conf_to_dict('./etc/dummyconf.txt')
print(tt)

