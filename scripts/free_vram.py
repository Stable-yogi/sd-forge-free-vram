"""
sd-forge-free-vram · scripts/free_vram.py
=========================================

A one-click **Free VRAM** button for Forge / Forge Neo.

Forge keeps the model in VRAM between runs (good for speed). But when you want the
GPU back for something else — an LLM, a video model, another UI — your only option
is normally to close Forge. This adds a button that **unloads all models and
releases the CUDA cache without restarting**: click it, use your GPU elsewhere,
then just press Generate again and Forge reloads the model on demand.

Built by Stable Yogi — https://stableyogi.com

How it works
------------
Uses Forge's own memory manager — the same path as Forge's internal "unload
checkpoint":

    backend.memory_management.unload_all_models()      # drop every loaded model
    backend.memory_management.soft_empty_cache(True)   # hand the freed VRAM back

It reads the live figure with ``torch.cuda.mem_get_info()`` on Forge's *active*
device, so on a multi-GPU box it reports the card Forge is actually using. Pure use
of Forge's public API — it can't corrupt a model or a generation; the worst case is
the next run reloads the model (a few seconds).

MIT licensed.
"""

from __future__ import annotations

import gradio as gr

from modules import scripts

__version__ = "1.0.0"


def _device_mem():
    """(free_gb, total_gb, device_name) for Forge's active CUDA device, or None."""
    try:
        import torch
        from backend import memory_management
        dev = memory_management.get_torch_device()
        if getattr(dev, "type", None) == "cuda":
            free, total = torch.cuda.mem_get_info(dev)
            name = torch.cuda.get_device_name(dev)
            return free / (1024 ** 3), total / (1024 ** 3), name
    except Exception:
        pass
    return None


def _status_md(freed_gb=None):
    m = _device_mem()
    if m is None:
        return "_GPU memory info unavailable (no CUDA device detected)._"
    free, total, name = m
    used = max(0.0, total - free)
    if freed_gb is None:
        head = ""
    elif freed_gb > 0.01:
        head = f"✅ Freed **{freed_gb:.2f} GB**.\n\n"
    else:
        head = "_Already clear — nothing to free._\n\n"
    return (
        f"{head}**{name}**  \n"
        f"{used:.2f} GB used · **{free:.2f} GB free** · {total:.2f} GB total"
    )


def _free_vram():
    before = _device_mem()
    try:
        from backend import memory_management
        memory_management.unload_all_models()
        memory_management.soft_empty_cache(True)
    except Exception as e:
        return f"⚠️ Couldn't free VRAM: {e}"
    after = _device_mem()
    freed = None
    if before and after:
        freed = max(0.0, after[0] - before[0])
    return _status_md(freed)


class FreeVramScript(scripts.Script):
    def title(self):
        return "Free VRAM"

    def show(self, is_img2img):
        return scripts.AlwaysVisible

    def ui(self, is_img2img):
        tab = "img2img" if is_img2img else "txt2img"
        with gr.Accordion("🧹 Free VRAM", open=False, elem_id=f"free_vram_acc_{tab}"):
            gr.Markdown(
                "Unload every model and hand the GPU memory back to the driver **without "
                "restarting Forge** — get your VRAM back for another app, then just press "
                "Generate again to reload on demand. _By Stable Yogi._"
            )
            status = gr.Markdown(_status_md())
            with gr.Row():
                free_btn = gr.Button("🧹 Free VRAM now", variant="primary")
                refresh_btn = gr.Button("🔄 Refresh", variant="secondary")
            # queue=False → runs on the web-server thread, instant, and never takes a
            # slot in the generation queue.
            free_btn.click(fn=_free_vram, outputs=[status], queue=False, show_progress=False)
            refresh_btn.click(fn=lambda: _status_md(), outputs=[status], queue=False, show_progress=False)
        return []


print(f"[free-vram] loaded v{__version__} (one-click VRAM unload via memory_management)", flush=True)
