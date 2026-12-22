"""Gradio app for summarizing text with Qwen3-4B-Instruct-2507."""

import gradio as gr
from transformers import pipeline

MODEL_ID = "Qwen/Qwen3-4B-Instruct-2507"
MAX_NEW_TOKENS = 256

# device_map="auto" lets Accelerate place the model on available hardware.
summarizer = pipeline(
    task="text-generation",
    model=MODEL_ID,
    device_map="auto",
    torch_dtype="auto",
)


def summarize_text(text: str) -> str:
    """Generate a concise summary for the supplied text."""
    if not text or not text.strip():
        raise gr.Error("Enter some text before requesting a summary.")

    messages = [
        {
            "role": "user",
            "content": (
                "Summarize the following text clearly and concisely. "
                "Preserve the key facts and do not add information.\n\n"
                f"{text.strip()}"
            ),
        }
    ]

    try:
        result = summarizer(
            messages,
            max_new_tokens=MAX_NEW_TOKENS,
            do_sample=False,
        )
        generated = result[0]["generated_text"]

        # Chat-style pipelines return the conversation as a list of messages.
        if isinstance(generated, list):
            return generated[-1]["content"].strip()

        return generated.strip()
    except Exception as exc:
        raise gr.Error(f"Summarization failed: {exc}") from exc


demo = gr.Interface(
    fn=summarize_text,
    inputs=gr.Textbox(
        label="Text to summarize",
        lines=10,
        placeholder="Paste an article, passage, or other text here...",
    ),
    outputs=gr.Textbox(label="Summary", lines=6),
    title="Qwen3-4B Text Summarizer",
    description=(
        "Generate concise, context-aware summaries with "
        "Qwen3-4B-Instruct-2507."
    ),
    flagging_mode="never",
)


if __name__ == "__main__":
    demo.queue().launch()
