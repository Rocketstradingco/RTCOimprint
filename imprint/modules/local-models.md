# Module: Local models

**Unlocked because** recon found a graphics card with 6 GB or more of video memory, and the owner is interested.
**Objective:** run a small AI model on their own hardware for private or bulk jobs, sized to what the card can actually hold.
**Why it matters:** a local model costs nothing per use and nothing leaves the PC. But it's much weaker than the big cloud models, and too big a model for the card crawls. Setting expectations is half this module.

```
memtool.py say --kind level --hold 0 "MODULE // LOCAL MODELS: putting the GPU to work"
```

## 1. What fits

Video memory must hold the model's weights plus working memory for the conversation (the context). Rough guide for 4-bit quantized models (Q4):

- 6-8 GB: up to about 7-8B parameters, with a moderate context.
- 12 GB: about 12-14B.
- 16-24 GB: about 20-32B.

When a model doesn't fit, most runners quietly move parts of it to the CPU. There's no error, it just gets very slow. A longer context also uses more video memory, so it's a dial. Check the real card size: Windows tools often report 4 GB for any card with more.

## 2. Pick a runner

- **Ollama**: a command line plus a local API at `http://localhost:11434`. Simple to script.
- **LM Studio**: a desktop app with a model browser. Good if the owner prefers clicking.

Check the card vendor's support first. NVIDIA works out of the box. With AMD, check the runner's documentation for that card, since some cards need the Vulkan backend. Install one runner (follow their approval mode), pull one model that fits, and run one test prompt. Through the API, set streaming off for scripts. Interactive commands can wait for input forever in a non-interactive shell.

## 3. When to use it

Good uses: private text the owner doesn't want sent to the cloud, bulk simple jobs (sorting, tagging, summarizing many small files), and experiments. Not good for: hard reasoning, or big code changes. Say this plainly.

## 4. Note it

A `fact` note: the runner, where models are stored, which models fit, measured speed (tokens per second from the test), and how to stop it.

## Undo

Uninstall the runner and delete its model folder (models are large, often 4-20 GB each).

## Check and report

Teach, don't just report (briefing rule 2): what this module added, why, and what it does for them, at the depth they chose.

The test prompt answered at a measured speed.

```
memtool.py say --kind done "MODULE CLEAR // local model <name> at N tok/s"
```
