import spaces
import gradio as gr
import uvicorn
from main import app

@spaces.GPU
def gpu_warmup(text: str):
    return f"GPU aktif untuk: {text}"

with gr.Blocks(title="UNIMED Menfess API") as demo:
    gr.Markdown("# UNIMED Menfess FastAPI Backend\nAPI aktif! Buka `/docs` untuk melihat endpoint.")
    inp = gr.Textbox(visible=False)
    out = gr.Textbox(visible=False)
    btn = gr.Button(visible=False)
    btn.click(fn=gpu_warmup, inputs=inp, outputs=out)

app = gr.mount_gradio_app(app, demo, path="/ui")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7860)