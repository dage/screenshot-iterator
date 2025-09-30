## Screenshot Iterator

Autonomous screenshot capture system for multimodal LLM coding assistants using Playwright.

This project provides a simple, reliable mechanism for AI agents to capture screenshots of web applications and use them for vision-guided iteration. The screenshot functionality is extracted from the battle-tested simple-vibe-iterator project.

### Features

- Headless browser screenshot capture using Playwright
- Console log, page error, and request failure tracking
- Smart wait mechanisms (network idle + quiet period detection)
- Multiple screenshot capture with configurable intervals
- Configurable viewport sizes
- Clean artifact storage in gitignored directory

### Setup

1. Create and activate a conda environment:
```bash
conda env create -f environment.yml
conda activate screenshot-iterator
```

2. Install Playwright browsers (required):
```bash
python -m playwright install
```

### Usage

Run the example to see the screenshot capture in action:
```bash
python example.py
```

This demonstration script writes a throwaway HTML file and all outputs directly into `artifacts/` so you can inspect the results right away.

### Recommended Workflow for Agents

When responding to user requests, follow the same workspace guidance outlined in `AGENTS.md`:
- Derive a concise project slug from the user's intent (for example, `galaxy-dashboard`).
- Create a dedicated folder such as `projects/galaxy-dashboard/` and save HTML, CSS, JS, and related assets there.
- Keep screenshots and render logs in the shared `artifacts/` directory so visual evidence remains centralized.
- Iterate by updating the project files, recapturing screenshots, and reviewing console logs.

### API

The core functionality is provided by `screenshot_capture.py`:

```python
from pathlib import Path
from screenshot_capture import capture_html, parse_viewport

project_slug = "galaxy-dashboard"  # derive from the user's intent
projects_root = Path("projects")
projects_root.mkdir(exist_ok=True)
project_dir = projects_root / project_slug
project_dir.mkdir(exist_ok=True)

artifacts_dir = Path("artifacts")
artifacts_dir.mkdir(exist_ok=True)

html_path = project_dir / "app.html"
html_code = "<!DOCTYPE html>..."  # provide the HTML you want to render
html_path.write_text(html_code)

logs = capture_html(
    html_path=html_path,
    out_pngs=[artifacts_dir / "shot1.png", artifacts_dir / "shot2.png"],
    viewport=parse_viewport("1920x1080"),
    interval_seconds=1.0,
)
```

**Parameters:**
- `html_path`: Path to HTML file to render
- `out_pngs`: List of output PNG paths (creates parent dirs automatically)
- `viewport`: Tuple of (width, height) for browser window
- `interval_seconds`: Wait time between multiple screenshots

**Returns:**
- List of dictionaries containing console logs, errors, and failed requests

### For AI Agents

See `AGENTS.md` for detailed instructions on how AI coding assistants should use this screenshot mechanism during autonomous iteration.

### Architecture

- `screenshot_capture.py`: Core Playwright-based screenshot capture with event tracking
- `example.py`: Demonstration of basic usage
- `artifacts/`: Gitignored directory for all generated screenshots and logs
- `projects/`: Created on demand; hosts project-specific workspaces derived from user intent
- `environment.yml`: Conda environment specification
- `requirements.txt`: Python package dependencies

### Notes

- Screenshots are saved to `artifacts/` which is gitignored
- The browser runs in headless mode for CI/automation compatibility
- Smart waiting ensures dynamic content is rendered before capture
- All browser events (console, errors, failures) are captured and returned
