from cProfile import label
import gradio as gr

def square_number(number):
    return number**2

interface = gr.Interface(
    fn=square_number,
    inputs=[gr.Slider(
        minimum=0,
        maximum=1000,
        step=1,
        label="Enter your text")],
    outputs= gr.Number(label="Result")
)

interface.launch()