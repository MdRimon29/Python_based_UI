from cProfile import label
import gradio as gr

def mul_numbers(a,b):
    return a*b

interface = gr.Interface(
    fn=mul_numbers,
    inputs=[gr.Number(label="First Number"), gr.Number(label="Second Number")],
    outputs= gr.Number(label="Sum")
)

interface.launch()