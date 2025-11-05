from cProfile import label
import gradio as gr

def text_count(file):
    text = file.name
    
    with open(text, 'r', encoding="utf_8") as f:
        content = f.read()
    word_count = len(content.split())
    return f"The file contains {word_count} words."
    
    
interface = gr.Interface(
    fn=text_count,
    inputs=gr.File(label="Upload a text file"),
    outputs= gr.Textbox(label="Word count result")
)

interface.launch()