# sd-forge-free-vram — a one-click "Free VRAM" button

A tiny extension for **Forge / Forge Neo** that adds a **🧹 Free VRAM** panel to txt2img and img2img.

Forge keeps your model in VRAM between runs so the next image is fast. But when you want the GPU back for
something else — a local LLM, a video model, another UI — you normally have to close Forge. This button
**unloads every model and hands the GPU memory back to the driver without restarting**. Click it, go use
your GPU elsewhere, then just press **Generate** again — Forge reloads the model on demand.

It also shows your live VRAM (used / free / total) and how much it just freed.

Built by [Stable Yogi](https://stableyogi.com).

## Install
1. Download this repo (**Code → Download ZIP**) or `git clone` it.
2. Put the `sd-forge-free-vram` folder into your Forge **`extensions/`** folder.
3. **Restart** Forge (a newly added extension needs a full restart, not just *Reload UI*), then refresh the page.
4. In **txt2img** or **img2img**, open the **🧹 Free VRAM** panel.

## Using it
- Click **🧹 Free VRAM now** to unload all models and release the cache — the readout shows how much was freed.
- Click **🔄 Refresh** to re-check current VRAM any time.
- To carry on generating, just press **Generate** — the model reloads automatically.

## Good to know
- **Safe by design.** It uses Forge's own memory manager (the same path as Forge's built-in "unload
  checkpoint"), so it can't corrupt a model or a run — the worst case is the next generation reloads the
  model, which takes a few seconds.
- **No dependencies.** It uses only Forge's own stack.
- On a **multi-GPU** machine it reports and frees the card Forge is actually using.

## License
MIT — see [LICENSE](LICENSE).

---

### More free tools by Stable Yogi

Small, free, open tools for local AI art — Forge / Forge Neo, AUTOMATIC1111, and ComfyUI.
Browse them all at **[github.com/Stable-yogi](https://github.com/Stable-yogi)** · more at **[stableyogi.com](https://stableyogi.com)**.
