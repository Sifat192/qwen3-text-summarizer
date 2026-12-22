# Qwen3-4B Text Summarizer

A text summarization app powered by **Qwen/Qwen3-4B-Instruct-2507**, Hugging Face Transformers, and Gradio. Paste a passage into the interface and generate a concise, context-aware summary.

## Overview

This project uses a pretrained instruction-tuned large language model (LLM) for prompt-based abstractive summarization. The model is loaded for inference; this repository does **not** train or fine-tune Qwen3.

## Model and stack

- **Model:** [Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- **Model task:** Instruction-following text generation
- **Inference:** Hugging Face Transformers
- **Interface:** Gradio
- **Language:** Python

## How it works

1. Load the pretrained Qwen3 model through the Transformers text-generation pipeline.
2. Accept source text through a Gradio textbox.
3. Send the text with a summarization instruction to the model.
4. Display the generated summary in the Gradio interface.

The application uses deterministic generation settings and limits each response to 256 new tokens.

## Repository structure

```text
qwen3-text-summarizer/
├── app.py                 # Main Gradio application and inference logic
├── text_summarizer.ipynb  # Notebook entry point
├── requirements.txt       # Python dependencies
├── .gitignore             # Files excluded from version control
├── LICENSE                # Apache License 2.0
└── README.md
```

## Setup and run locally

### 1. Clone the repository

```bash
git clone https://github.com/Sifat192/qwen3-text-summarizer.git
cd qwen3-text-summarizer
```

### 2. Create and activate a virtual environment (recommended)

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

Install the PyTorch build appropriate for your system from the [official PyTorch instructions](https://pytorch.org/get-started/locally/), then install the remaining dependencies:

```bash
pip install -r requirements.txt
```

### 4. Launch the app

```bash
python app.py
```

Open the local Gradio URL printed in your terminal.

## Run in Google Colab / Jupyter

The `text_summarizer.ipynb` notebook is a lightweight entry point. Clone or upload this repository into your notebook environment, install the dependencies, and run its cells. A GPU runtime is recommended.

## Hardware and model download

Qwen3-4B contains approximately four billion parameters and requires substantial memory. A compatible GPU is recommended; CPU inference may be very slow and may exceed available system memory. The model weights are downloaded from Hugging Face on first use and are **not** stored in this repository.

## Current scope

- Pretrained Qwen3 model inference.
- Prompt-based abstractive summarization.
- Gradio user interface.
- Basic empty-input validation and bounded response generation.

## Possible next improvements

- Add selectable summary styles or lengths.
- Add a maximum input size with a clear user-facing message.
- Add example inputs and output screenshots.
- Add automated tests for input validation and response extraction.
- Add deployment instructions for Hugging Face Spaces.

## Acknowledgements

- [Qwen](https://huggingface.co/Qwen) for the pretrained model.
- [Hugging Face Transformers](https://github.com/huggingface/transformers) for model inference.
- [Gradio](https://github.com/gradio-app/gradio) for the interface.

## License

This project is distributed under the [Apache License 2.0](LICENSE).

---

**Author:** [Sifat192](https://github.com/Sifat192)
