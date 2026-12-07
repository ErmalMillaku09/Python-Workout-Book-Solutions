
def menu(**kwargs):

    while True:
        choices = '/'.join(kwargs)
        inp = input(f"Enter an option from the list {choices}:")

        if inp in kwargs:
            return kwargs[inp]()
        print("Not a valid option")




def func_a():
    return "A"

def func_b():
    return "B"

if __name__ == '__main__':

    def menu_test2(inp, **kwargs):
            if inp in kwargs:
                return kwargs[inp]()



    outputs = []
    for i in ['a','b']:
        ret = menu_test2(i,a=func_a, b=func_b)
        outputs.append(ret)
    print(outputs)
    if outputs !=['A','B']:
        print('Failed')
    else: print("Pass")
