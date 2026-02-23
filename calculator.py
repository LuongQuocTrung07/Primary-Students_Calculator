import tkinter
import math

button_values = [
    ["⌫", "AC", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "+", "-", "="]
top_symbols = ["⌫", "AC", "%"]

row_sz = len(button_values) #count the rows
column_sz = len(button_values[0]) #count the columns

color_grey = ["#c0c0c0"]
color_black = ["#000000"]
color_orange = ["#ffa500"]
color_white = ["#ffffff"]
color_dark_grey = ["#808080"]

#window
window = tkinter.Tk() #create a window
window.title("Calculator")
window.resizable(False,False) # unallowed to change the height, width size

frame = tkinter.Frame(window) #create a frame which is the body of window
label = tkinter.Label(frame, text ="0", font =("Times New Roman", 40), background = color_black, foreground = color_white, anchor = "e", width = column_sz)  #create a label which is the head of the frame

label.grid(row = 0, column = 0, columnspan = column_sz, sticky = "we") #we = label stretch from west to east (left to right)

for row in range(row_sz):
    for column in range(column_sz):
        value = button_values[row][column]
        button = tkinter.Button(frame, text = value, font =("Times New Roman", 30), width = column_sz-1, height = 1, command = lambda value = value: button_clicked(value))

        if value in top_symbols:
            button.config(foreground = color_black, background = color_grey)
        elif value in right_symbols:
            button.config(foreground = color_white, background = color_orange)
        else:
            button.config(foreground = color_white, background = color_dark_grey)

        button.grid(row = row+1, column = column) #the row 0 is the place of label so button start from row 1

frame.pack()

#A+B, A-B, A*B, A/B
A = "0"
B = None
operator = None

def clear_all():
    global A, B, operator
    A = "0"
    B = None
    operator = None

def remove_zero_decimal(num):
    if num%1==0:
        num = int(num)
    return str(num)

def backspace(text):
    return text[:-1]

def button_clicked(value):
    global top_symbols, right_symbols, label, A, B, operator #initialize variables to global to change the real value of each variables

    if value in right_symbols:
        if value == "=":
            if A is not None and operator is not None:
                B = label["text"]
                numA = float(A)
                numB = float(B)

                if operator == "÷":
                    label["text"] = remove_zero_decimal(numA/numB)
                elif operator == "×":
                    label["text"] = remove_zero_decimal(numA*numB)
                elif operator == "+":
                    label["text"] = remove_zero_decimal(numA+numB)
                elif operator == "-":
                    label["text"] = remove_zero_decimal(numA-numB)

                clear_all()
        elif value in "÷×+-":
            if operator is None:
                A = label["text"]
                label["text"] = "0"
                B = "0"
            operator = value
    elif value in top_symbols:
        if value == "AC":
            clear_all()
            label["text"] = "0"
        elif value == "%":
            result = float(label["text"])/100
            label["text"] = remove_zero_decimal(result)
        elif value == "⌫":
            if len(label["text"]) > 1:
                label["text"] = backspace(label["text"])
            else:
                label["text"] = "0"
    else:
        if value == ".":
            if value not in label["text"]:
                label["text"] += value
        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value
            else:
                label["text"] += value
        elif value == "√":
            num = float(label["text"])
            if num>=0:
                label["text"] = remove_zero_decimal(math.sqrt(num))
        



#set the position of the window to the center of e screen
window.update() #update the new size of dimensions
window_width = window.winfo_width()
window_height = window.winfo_height()

screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width - window_width)/2)
window_y = int((screen_height - window_height)/2)

#format "(w)x(h)+(x)+(y)"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}") #after get the new size of width+height, this will set the window follow the format which is at the center


window.mainloop() #stay open


