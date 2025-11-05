from cProfile import label
import gradio as gr

def resize_image(image, height, width):
    resized = image.resize(height,width)
    return resized
    
interface = gr.Interface(
    fn=resize_image,
    inputs=[
        gr.Image(type="pil", label="Upload a image"),
        gr.Number(label="Width(px)"),
        gr.Number(label="Height(px)")
    ],
    outputs= gr.Textbox(label="Word count result")
)

interface.launch()