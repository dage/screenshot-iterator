# AI Agent Instructions for Screenshot-Based Iteration

## Overview

This project provides autonomous screenshot capture for multimodal LLM coding assistants. Use this mechanism to capture visual feedback from web applications and iterate based on vision analysis.

## Core Workflow

When working with graphical web applications, follow this iteration pattern:

1. **Generate/modify HTML code**
2. **Capture screenshot** using `screenshot_capture.py`
3. **Analyze screenshot** visually (if you have vision capabilities)
4. **Iterate** based on visual feedback and console logs

## Project Naming and Workspace

Before writing files, derive a concise project name from the user's goals (for example, `galaxy-dashboard`). Use that slug to create a dedicated folder at the repository root to store the project's HTML, CSS, JavaScript, and related assets. Keep screenshots and render logs in the shared `artifacts/` directory so visual evidence remains centralized for every project.

## How to Capture Screenshots

### Basic Usage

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

# Save HTML to file inside the project workspace
html_path = project_dir / "app.html"
html_path.write_text(html_code)

# Capture screenshot
logs = capture_html(
    html_path=html_path,
    out_pngs=[artifacts_dir / "screenshot.png"],
    viewport=parse_viewport("1920x1080"),
    interval_seconds=1.0,
)
```

### Multiple Screenshots

For animations or time-based content, capture multiple screenshots:

```python
# Continue using artifacts_dir from the basic usage snippet
screenshots = [
    artifacts_dir / "frame_1.png",
    artifacts_dir / "frame_2.png",
    artifacts_dir / "frame_3.png",
]

logs = capture_html(
    html_path=html_path,
    out_pngs=screenshots,
    viewport=(1280, 720),
    interval_seconds=0.5,  # 500ms between captures
)
```

### Viewport Sizes

Common viewport sizes:
- Desktop: `(1920, 1080)` or `(1280, 720)`
- Tablet: `(768, 1024)`
- Mobile: `(375, 667)` or `(414, 896)`

Use `parse_viewport("1920x1080")` for string-based input.

## Console Log Analysis

The `capture_html` function returns console logs, errors, and network failures:

```python
logs = capture_html(...)

for entry in logs:
    log_type = entry["type"]  # "log", "error", "warning", "pageerror", "requestfailed"
    message = entry["text"]
    location = f"{entry['url']}:{entry['line']}" if entry["url"] else "unknown"
    
    if log_type == "error" or log_type == "pageerror":
        # Handle JavaScript errors
        print(f"Error at {location}: {message}")
    elif log_type == "requestfailed":
        # Handle network failures
        print(f"Request failed: {message}")
```

## Iteration Strategy

### 1. Initial Implementation
- Choose a descriptive project name, create the corresponding folder, and place all working files there
- Create HTML based on requirements inside that project folder
- Capture screenshot
- Analyze visual output

### 2. Bug Fixes
- If console logs show errors, fix JavaScript/HTML issues
- If screenshot shows layout problems, adjust CSS
- Re-capture and verify fixes

### 3. Feature Additions
- Implement new features
- Capture before/after screenshots
- Compare visual changes
- Validate functionality through logs

### 4. Refinement
- Capture screenshots at different viewport sizes
- Test animations with multiple timed screenshots
- Verify responsive behavior

## Best Practices

### File Management
- Maintain a dedicated folder per project (e.g., `projects/galaxy-dashboard/`) and store HTML, CSS, JS, and assets there
- Keep screenshots and logs in the repository-wide `artifacts/` directory to avoid scattering render evidence
- Use descriptive filenames with timestamps if needed
- Clean up old artifacts between iterations

### Screenshot Timing
- For static content: single screenshot is sufficient
- For animations: capture 2-3 frames with 0.5-1s intervals
- For loading states: wait for network idle (handled automatically)

### Error Handling
- Always check console logs for JavaScript errors
- Look for `pageerror` and `requestfailed` entries
- Fix errors before proceeding to next iteration

### Viewport Selection
- Use realistic viewport sizes for target devices
- Test critical breakpoints (mobile, tablet, desktop)
- Capture multiple viewports for responsive designs

## Example Iteration Loop

```python
from pathlib import Path
from screenshot_capture import capture_html, parse_viewport
import json

def iterate_on_html(html_code: str, iteration: int, project_slug: str) -> dict:
    """Single iteration: save, capture, analyze."""
    projects = Path("projects")
    artifacts = Path("artifacts")
    projects.mkdir(exist_ok=True)
    artifacts.mkdir(exist_ok=True)

    project_dir = projects / project_slug
    project_dir.mkdir(exist_ok=True)

    # Save HTML
    html_file = project_dir / f"iteration_{iteration}.html"
    html_file.write_text(html_code)

    # Capture screenshot
    screenshot = artifacts / f"{project_slug}_screenshot_{iteration}.png"
    logs = capture_html(
        html_path=html_file,
        out_pngs=[screenshot],
        viewport=parse_viewport("1920x1080"),
    )

    # Save logs
    logs_file = artifacts / f"{project_slug}_logs_{iteration}.json"
    logs_file.write_text(json.dumps(logs, indent=2))
    
    # Analyze results
    errors = [log for log in logs if log["type"] in ("error", "pageerror")]
    
    return {
        "html_file": str(html_file),
        "screenshot": str(screenshot),
        "logs_file": str(logs_file),
        "error_count": len(errors),
        "has_errors": len(errors) > 0,
    }

# Example usage in iteration loop
project_slug = "galaxy-dashboard"  # derive this from the user's intent
for i in range(3):
    result = iterate_on_html(current_html, i, project_slug)
    if not result["has_errors"]:
        print(f"Iteration {i}: Success!")
        break
    else:
        print(f"Iteration {i}: {result['error_count']} errors, fixing...")
        # Analyze screenshot and logs, then modify current_html
```

## Integration with Multimodal LLMs

If you have vision capabilities:

1. **Capture screenshot** as shown above
2. **Read screenshot** into your context (if supported)
3. **Analyze visually**: layout, colors, positioning, rendering issues
4. **Compare with requirements**: does it match the specification?
5. **Generate fixes**: based on visual and console log feedback

If you don't have vision capabilities:
- Rely heavily on console logs
- Use semantic HTML structure
- Follow established patterns
- Request human visual verification when needed

## Troubleshooting

**Screenshots are blank:**
- Check that HTML file exists and is valid
- Verify no JavaScript errors preventing rendering
- Increase `interval_seconds` for slow-loading content

**Console logs missing:**
- Logs are captured automatically during rendering
- Empty logs means no console output (which is normal for simple pages)

**Playwright errors:**
- Ensure browsers are installed: `python -m playwright install`
- Check that conda environment is activated

## Summary

As an AI agent working with this system:
1. Derive a project-specific folder name from the user's intent and write HTML, CSS, and JS there
2. Call `capture_html()` to get screenshots and logs, saving those outputs in `artifacts/`
3. Analyze results (visually if possible, logs always)
4. Iterate based on feedback
5. Repeat until requirements are met

This enables autonomous, vision-guided iteration without human intervention.
