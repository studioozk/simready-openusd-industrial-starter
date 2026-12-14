# SimReady OpenUSD Industrial Starter Pack

**CC BY 4.0 SimReady OpenUSD assets and domain-randomized (DR) scenes** for semiconductor and logistics robotics simulation, verified directly in **NVIDIA Isaac Sim 6.2** with **0 errors and 0 PhysX warnings**.

![SimReady Preview Grid](assets/preview_grid.png)

## Downloads

| Edition | Contents | License | Link |
| :--- | :--- | :--- | :--- |
| **Free Starter Pack (v0.1)** | 4 OpenUSD Assets + 3 DR Scenes | CC BY 4.0 | [Hugging Face](https://huggingface.co/datasets/studioozk/simready-industrial-starter-v0.1) |
| **Extended Kit (v0.2)** | 10 Assets, 30 Verified Scenes, `simready-dr` CLI | Commercial | [Gumroad](https://studioozk.gumroad.com/l/simready-industrial-dr-v02) |

## What's Included (v0.1 Free Starter)

- **4 SimReady OpenUSD Assets:**
  - `semi_cabinet_door_01` (articulated cabinet)
  - `logistics_slide_drawer_01` (articulated slide drawer)
  - `semi_foup_300mm_01` (300mm FOUP)
  - `logistics_tote_bin_01` (industrial tote bin)
- **3 Domain-Randomized (DR) Scenes** + corresponding **ground-truth JSON**
- **Standardized Physics & Units:** Z-up, meters, kilograms, rigid-body / collider setup validated in Isaac Sim 6.2

## Quick Stage Check (`usd-core`)

```bash
pip install usd-core
python examples/inspect_usd.py path/to/scene.usda
```

## Note

*Provided as-is as an open community resource (no active support or maintenance).*
