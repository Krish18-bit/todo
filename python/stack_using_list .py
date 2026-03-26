
size = 5
top =-1
bottom = -1
stack =[]
def push():
    global top,bottom
    if(top == size-1):
        print("stack is full")

    elif(bottom == -1):
        x = int(input("Enter a element ="))
        stack.append(x)
        bottom = 0
        top =0

    else:
        x = int(input("Enter a element ="))
        stack.append(x)
        top = top +1

def pop():
    global top
    if(top == -1):
        print("stack is empty")
    else:  
        print(f"the element {stack[-1]} is poped")
        stack.pop()
        top = top -1

def peek():
    print(stack[-1])

def display():
    if(top == -1):
        print("stack is empty")
    else:
        for i in range(len(stack)-1,-1,-1):
            print(stack[i])
def main():
        ch = 0
        while(ch != 5):
            print("\n---menu---")
            print("\n1.push\n2.pop\n3.peek\n4.display\n5.exit")
            ch = int(input("enter your choice="))
            if(ch == 1):
                push()
            elif(ch ==2):
                pop()
            elif(ch==3):
                peek()
            elif(ch==4):
                display()
            elif(ch == 5):
                exit
            else:
                print("enter valid input")   

if __name__ == "__main__":
    main()

            


