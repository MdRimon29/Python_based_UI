from cProfile import label
from random import choices
import gradio as gr

def check_answer(selected_option):
    corrected_answer = "Python"
    
    if selected_option == corrected_answer:
        return "Correct! Python is the right answer."
    else: 
        return "Oops! That's not correct. The right answer is Python."
    
interface = gr.Interface(
    fn=check_answer,
    inputs= gr.Radio(
        choices=["Java","C++","Python","JavaScript"],
        label="Which programming language is known as the snake?"
    ),
    outputs= gr.Textbox(label="Your Result")
)

interface.launch()