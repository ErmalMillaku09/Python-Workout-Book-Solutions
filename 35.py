import string
import json
d1 = {char : index for index, char  in enumerate(string.ascii_lowercase,1)}

def gematria_for(word):
    total = 0
    for char in word:
        total += d1[char]
    return total

def gematria_equal_words(word, filename):
    total = gematria_for(word)
    return [match for line in open(filename)
            for match in line.split()
            if(gematria_for(match.lower()) == total)]

# print(gematria_equal_words('cat','./etc/wordz.txt'))

def conf_to_dict(filename):
    return {key : value for line in open(filename)
            if '=' in line.split()
            for key,sep,value in [line.partition('=')]
            }

def conf_to_dict2(filename):
    def cast_to_int(val):
        try:
            int(val)
            return True
        except:
            return False

    return {key : value[:-1] for line in open(filename)
            if '=' in line.split()
            for key,sep,value in [line.partition('=')]
            if cast_to_int(value)
            }

def cities_to_dict(filename):
    with open(filename, 'r') as infile:
        data = json.load(infile)
        return {
            obj['city']: obj['population']
            for obj in data
        }


def gematria_dict():
    return {char:index for index, char in enumerate(string.ascii_lowercase,1)}

GEMATRIA = gematria_dict()

def gematria_for2(word):
    return sum(GEMATRIA.get(one_char,0) for one_char in word)

def gematria_equal_words(input_word, filename):
    our_score = gematria_for2(input_word.lower())
    return [one_word.strip()
            for one_word in open(filename)
            if gematria_for2(one_word)== our_score]

temperatures = {
    'Pristina': 10,
    'London': 32,
    'Paris': 20,
    'Berlin': 12,
    'Tokyo': 25
}

temp_celc = {
    key:(value-32)*5/9 for key, value in temperatures.items()}

books = [
    ('George Orwell', '1984', 15.99),
    ('J.R.R. Tolkien', 'The Hobbit', 12.50),
    ('Frank Herbert', 'Dune', 18.99),
    ('Stephen King', 'The Shining', 14.75),
    ('J.K. Rowling', 'Harry Potter', 22.00),
    ('Agatha Christie', 'Murder on the Orient Express', 11.99),
    ('Ernest Hemingway', 'The Old Man and the Sea', 9.99),
    ('Jane Austen', 'Pride and Prejudice', 10.50)
]

book_dict = {
    item[1] : subdict for item in books
    if(subdict:={'a' :  item[0].split()[0], 'b' :  item[0].split()[1], 'c' :  item[2]} )
}

currencies = {
    'Euro': 1.08,
    'British Pound': 1.27,
    'Japanese Yen': 0.0067,
    'Swiss Franc': 1.12,
    'Canadian Dollar': 0.72,
    'Australian Dollar': 0.65,
    'Indian Rupee': 0.012,
    'Chinese Yuan': 0.14,
    'Mexican Peso': 0.058,
    'Norwegian Krone': 0.095
}

def conver_curr(dd):
   currency =  input('What currency you use?: ')
   currency_index = 1/dd[currency]

   temp = {key: value*currency_index for key, value in currencies.items()}
   temp['US-Dollar'] = temp.pop(currency)
   return temp
print(conver_curr(currencies))