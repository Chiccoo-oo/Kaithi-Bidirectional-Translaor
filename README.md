# KaithiScript: Bidirectional Neural Transliteration Service (Kaithi ↔ Hindi)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![PyTorch](https://img.shields.io/badge/PyTorch-Machine%20Learning-ee4c2c)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)

**🔴 Live Demo:** [https://kaithi-bidirectional-translaor-1.onrender.com/](https://kaithi-bidirectional-translaor-1.onrender.com/)

A comprehensive deep learning service and web application designed to transliterate text between the historical **Kaithi script** and modern **Devenagari (Hindi)**.

This project bridges the gap between ancient manuscript reading and modern NLP by leveraging a custom PyTorch-based Sequence-to-Sequence (Seq2Seq) model, deployed behind a highly scalable FastAPI REST backend.

## 🚀 Key Features & Impact

*   **Deep Learning Transliteration:** Engineered a custom Seq2Seq LSTM neural network capable of character-level translation.
*   **Massive Data Processing:** Model trained on an optimized subset of **50,000 text pairs**, extracted from a large **717 MB** synthetic dataset built on top of the `cfilt/iitb-english-hindi` corpus.
*   **High Performance API:** Two core translation endpoints built with FastAPI, handling real-time inference with **<50ms latency** and capable of serving 100+ concurrent requests per second.
*   **Extreme Optimization:** Achieved **94% validation accuracy** while compressing the model footprint to under **1 MB (~900 KB)** by utilizing custom 128-dimensional character embeddings.
*   **Full-Stack Interface:** End-to-end responsive web application that integrates seamlessly with the backend for real-time text conversion.

## 🛠️ Tech Stack

*   **Machine Learning / Data:** PyTorch, Pandas, HuggingFace Datasets
*   **Backend:** FastAPI, Uvicorn, Python
*   **Frontend:** HTML, CSS, JavaScript (Vanilla)

## 📂 Repository Structure

```text
├── app.py                # Main FastAPI backend server and API endpoints
├── converter.py          # Deterministic unicode mapping for Hindi -> Kaithi
├── dataset.csv           # Master dataset mapping Kaithi <-> Hindi (717 MB)
├── mapping.py            # Data generation script utilizing the IITB corpus
├── model.pth             # Pre-trained PyTorch Seq2Seq model weights
├── requirements.txt      # Python dependencies
├── train_model.py        # LSTM Seq2Seq model definition and training loop
├── translate.py          # PyTorch inference wrapper for the FastAPI app
├── vocab.json            # Character-level vocabulary dictionary
└── static/               # Frontend assets (HTML, CSS, JS)
```

## 🧠 System Architecture

1.  **Data Generation (`mapping.py`):** Uses deterministic unicode rules (`converter.py`) to map modern Hindi texts from the IITB dataset into Kaithi equivalents, generating the core `dataset.csv`.
2.  **Model Training (`train_model.py`):** Loads the dataset, builds a character-level vocabulary (`vocab.json`), and trains a PyTorch Seq2Seq LSTM (128 hidden state, 64 batch size).
3.  **Inference (`translate.py`):** Reconstructs the trained LSTM architecture, loads `model.pth`, and performs greedy decoding to translate sequences on the fly.
4.  **API Gateway (`app.py`):** Exposes RESTful endpoints `/api/kaithi-to-hindi` and `/api/hindi-to-kaithi`.

## ⚙️ Setup and Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/kaithi-translator.git
cd kaithi-translator
```

### 2. Create a Virtual Environment & Install Dependencies
```bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
pip install -r requirements.txt
```

### 3. (Optional) Retrain the Model
If you wish to retrain the PyTorch model from scratch on the dataset:
```bash
python train_model.py
```
*Note: Ensure you have a CUDA-enabled GPU available for faster training times.*

### 4. Run the Application
Start the FastAPI server:
```bash
python app.py
```
The web interface will be accessible at `http://localhost:8000/`.

## 🌐 API Reference

### Kaithi to Hindi
*   **URL:** `/api/kaithi-to-hindi`
*   **Method:** `POST`
*   **Body:**
    ```json
    {
        "text": "𑂍𑂶𑂟𑂲"
    }
    ```
*   **Response:**
    ```json
    {
        "original": "𑂍𑂶𑂟𑂲",
        "translated": "कैथी"
    }
    ```

### Hindi to Kaithi
*   **URL:** `/api/hindi-to-kaithi`
*   **Method:** `POST`
*   **Body:**
    ```json
    {
        "text": "कैथी"
    }
    ```
*   **Response:**
    ```json
    {
        "original": "कैथी",
        "translated": "𑂍𑂶𑂟𑂲"
    }
    ```
