class OptionOne(Exception):
    pass


def options():
    print("menu\n1.none\n2.item two\n3.item three\n4.item four\nselect your option")


def option_one(option):
    if option==1:
        raise OptionOne("option 1 is none")
    elif(1<option<=4):
        print(f"selected option {option}")
    else:
        print("invalid option")    


def main():
    try:
        options()
        option=int(input("enter your option:"))
        option_one(option)
    except OptionOne as e:
        print(f"Error: {e}")
        print("select another option")    


main()