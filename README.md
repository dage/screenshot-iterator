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

This will:
- Create a demo HTML file in `artifacts/`
- Capture two screenshots at 1920x1080 resolution
- Save console logs as JSON
- Display captured log entries

### API

The core functionality is provided by `screenshot_capture.py`:

```python
from pathlib import Path
from screenshot_capture import capture_html, parse_viewport

# Capture screenshots
logs = capture_html(
    html_path=Path("myfile.html"),
    out_pngs=[Path("artifacts/shot1.png"), Path("artifacts/shot2.png")],
    viewport=(1920, 1080),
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
- `environment.yml`: Conda environment specification
- `requirements.txt`: Python package dependencies

### Notes

- Screenshots are saved to `artifacts/` which is gitignored
- The browser runs in headless mode for CI/automation compatibility
- Smart waiting ensures dynamic content is rendered before capture
- All browser events (console, errors, failures) are captured and returned
