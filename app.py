import torch
import gradio as gr
from transformers import pipeline

#from transformers import pipeline
#pipe = pipeline("summarization", model="facebook/bart-large-cnn")

summarizer = pipeline("text-generation", model="Qwen/Qwen3-4B-Instruct-2507")

def SUMMARY(text):
  message_history = [{"role": "user", "content": f"Summarize the following text:\n\n{text}"}]
  return summarizer(message_history)[0]["generated_text"][-1]["content"]


#demo = gr.Interface(fn=SUMMARY, inputs="textbox", outputs="textbox")
demo = gr.Interface(fn=SUMMARY,
                    inputs=[gr.Textbox(label="Input text to summarize",lines=6)],
                    outputs=[gr.Textbox(label="Summarized text",lines=4)],
                    title="Text Summarizer Using QWEN3-4b",
                    description="THIS APPLICATION WILL BE USED TO SUMMARIZE THE TEXT")

#demo.launch(share=True)
demo.launch(debug=True)