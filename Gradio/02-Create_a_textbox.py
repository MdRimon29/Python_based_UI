from cProfile import label
import gradio as gr

def reverse_text(text):
    return text[::-1]

interface = gr.Interface(
    fn=reverse_text,
    inputs=[gr.Textbox(label="Enter your text")],
    outputs= gr.Textbox(label="Sum")
)

interface.launch()