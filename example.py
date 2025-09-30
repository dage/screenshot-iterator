# example.py
from pathlib import Path
from screenshot_capture import capture_html, parse_viewport
import json
import secrets


def main():
    """Example usage of the screenshot capture functionality."""
    
    # Prepare project and artifact directories
    project_dir = Path("projects/examples")
    project_dir.mkdir(parents=True, exist_ok=True)

    artifacts_dir = Path("artifacts")
    artifacts_dir.mkdir(exist_ok=True)

    verification_code = "".join(secrets.choice("0123456789") for _ in range(4))

    html_file = project_dir / "demo.html"
    html_content = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Screenshot Demo</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            margin: 0;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }}
        .container {{
            text-align: center;
            color: white;
            padding: 2rem;
            max-width: 540px;
        }}
        h1 {{
            font-size: 3rem;
            margin: 0;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }}
        p {{
            font-size: 1.5rem;
            margin-top: 1rem;
            opacity: 0.9;
        }}
        .timestamp {{
            margin-top: 2rem;
            font-size: 1rem;
            opacity: 0.7;
        }}
        .code {{
            margin-top: 2.5rem;
            font-size: 2rem;
            font-weight: bold;
            letter-spacing: 0.4rem;
            padding: 0.75rem 1.25rem;
            border-radius: 0.75rem;
            background-color: rgba(0, 0, 0, 0.25);
            display: inline-block;
        }}
        .code span {{
            color: #ffe58f;
        }}
    </style>
    <script>
        console.log("Demo page loaded successfully!");
        console.log("Timestamp:", new Date().toISOString());
        console.log("Verification code: {verification_code}");
    </script>
</head>
<body>
    <div class="container">
        <h1>Screenshot Iterator Demo</h1>
        <p>Autonomous screenshot capture for AI agents</p>
        <div class="timestamp" id="time"></div>
        <div class="code" id="code"><span>{verification_code}</span></div>
    </div>
    <script>
        document.getElementById('time').textContent = new Date().toLocaleString();
    </script>
</body>
</html>"""

    html_file.write_text(html_content)
    print(f"Created demo HTML: {html_file}")
    print(f"Verification code for this run: {verification_code}")
    
    # Capture screenshots
    screenshot_paths = [
        artifacts_dir / "screenshot_1.png",
        artifacts_dir / "screenshot_2.png",
    ]
    
    print(f"\nCapturing screenshots...")
    viewport = parse_viewport("1920x1080")
    logs = capture_html(
        html_path=html_file,
        out_pngs=screenshot_paths,
        viewport=viewport,
        interval_seconds=0.5,
    )
    
    print(f"\nCaptured {len(screenshot_paths)} screenshots:")
    for path in screenshot_paths:
        print(f"  - {path} ({path.stat().st_size} bytes)")
    
    # Save console logs
    if logs:
        logs_file = artifacts_dir / "console_logs.json"
        logs_file.write_text(json.dumps(logs, indent=2))
        print(f"\nSaved {len(logs)} console logs to: {logs_file}")
        print("\nConsole log entries:")
        for log in logs:
            print(f"  [{log['type']}] {log['text']}")
    else:
        print("\nNo console logs captured.")
    
    print("\nDone! Check the artifacts/ directory for outputs.")


if __name__ == "__main__":
    main()
