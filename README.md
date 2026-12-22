# Qwen3-4B Text Summarizer

An LLM-powered text summarization application built with **Qwen3-4B-Instruct-2507**, Hugging Face Transformers, and Gradio. Enter a passage of text and generate a concise summary through a simple interactive interface.

## Overview

This project uses a pretrained instruction-tuned Qwen3 model for abstractive text summarization. Rather than training a model from scratch, it provides the model with a summarization instruction and uses its generated response as the summary.

### Model

- **Model:** [Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- **Task:** Instruction-following text generation
- **Framework:** Hugging Face Transformers
- **Interface:** Gradio

## How it works

1. Load the pretrained Qwen3-4B-Instruct model using the Transformers `pipeline` API.
2. Accept text from the Gradio textbox.
3. Construct a user prompt asking the model to summarize the supplied text.
4. Generate a response and display the summary in the Gradio interface.

## Project structure

```text
qwen3-text-summarizer/
├── text_summarizer.ipynb   # Model loading, summarization function and Gradio demo
└── README.md
```

The notebook is the current implementation and starting point for running the project.

## Requirements

- Python 3.10 or newer
- PyTorch
- Transformers
- Accelerate
- Gradio

Install the dependencies:

```bash
pip install torch transformers accelerate gradio
```

For reproducible environments, use a compatible PyTorch build for your operating system and hardware. The model is downloaded from Hugging Face the first time it is loaded.

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/Sifat192/qwen3-text-summarizer.git
   cd qwen3-text-summarizer
   ```

2. Install the dependencies listed above.

3. Open and run `text_summarizer.ipynb` in Jupyter Notebook, JupyterLab, or Google Colab. Run the cells in order.

4. The final cell launches the Gradio interface. Open the local URL printed by Gradio, enter text, and submit it to generate a summary.

## Hardware considerations

Qwen3-4B is a 4-billion-parameter model. Loading and running it requires substantial memory, and performance depends on available system RAM, GPU memory, and the selected PyTorch configuration. A compatible GPU is recommended. The model weights are fetched from Hugging Face; they are not stored in this repository.

## Current scope

- Pretrained-model inference (no training or fine-tuning).
- Prompt-based abstractive summarization.
- Interactive Gradio textbox interface.

## Future improvements

- Add configurable summary lengths (short, medium, and detailed).
- Add input validation and clearer error handling.
- Configure generation limits and inference settings.
- Move reusable application logic into a standalone `app.py`.
- Add example inputs, output samples, and interface screenshots.
- Add tests and pinned dependency versions.

## Acknowledgements

- [Qwen](https://huggingface.co/Qwen) for the pretrained model.
- [Hugging Face Transformers](https://github.com/huggingface/transformers) for model inference.
- [Gradio](https://github.com/gradio-app/gradio) for the interactive interface.

---

**Author:** [Sifat192](https://github.com/Sifat192)
