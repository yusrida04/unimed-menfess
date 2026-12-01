import gradio as gr
import uvicorn
from main import app  # mengimpor aplikasi FastAPI kamu

with gr.Blocks(title="UNIMED Menfess API") as demo:
    gr.Markdown("# UNIMED Menfess FastAPI Backend\nAPI aktif! Buka `/docs` untuk melihat endpoint.")

# Gabungkan Gradio ke FastAPI agar semua route (/menfess, /docs) tetap berada di root URL
app = gr.mount_gradio_app(app, demo, path="/ui")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7860)