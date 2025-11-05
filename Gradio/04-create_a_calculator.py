from cProfile import label
import gradio as gr

def calculator(number1, number2, operation):
    if operation=="Addition":
        return number1+number2
    elif operation=="Subtraction":
        return number1-number2
    elif operation=="Multiplication":
        return number1*number2
    else:
        return number1/number2

interface = gr.Interface(
    fn=calculator,
    inputs=[
        gr.Number(label="Enter First Number"),
        gr.Number(label="Enter Second Number"),
        gr.Dropdown(choices=["Addition",
                             "Subtraction",
                             "Multiplication",
                             "Division"])
        ],
    outputs= gr.Number(label="Result")
)

interface.launch()