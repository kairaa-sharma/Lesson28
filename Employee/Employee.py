class employee:
    def __init__(self):
        print("Employee Created")

    def __del__(self):
        print("Destructor Called")

def create_obj():
    print("Making object ...")
    obj = employee()
    print("Function End ...")
    return obj 

print("Calling create_obj function ...")
obj = create_obj()
print("Program End ...")