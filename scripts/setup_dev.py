#!/usr/bin/env python3
"""Development setup script."""

import subprocess
import sys
from pathlib import Path


def run_command(cmd: list[str], description: str) -> None:
    """Run a command and handle errors."""
    print(f"⚙️  {description}...")
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        if result.stdout:
            print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        if e.stdout:
            print("STDOUT:", e.stdout)
        if e.stderr:
            print("STDERR:", e.stderr)
        sys.exit(1)


def main() -> None:
    """Set up development environment."""
    project_root = Path(__file__).parent.parent

    print("🚀 Setting up Agent Ghostwriter development environment")
    print(f"📁 Project root: {project_root}")

    # Install dependencies
    run_command(
        ["poetry", "install", "--with", "dev,test,docs"], "Installing dependencies"
    )

    # Install pre-commit hooks
    run_command(
        ["poetry", "run", "pre-commit", "install"], "Installing pre-commit hooks"
    )

    # Create necessary directories
    templates_dir = project_root / "templates"
    output_dir = project_root / "output"

    templates_dir.mkdir(exist_ok=True)
    output_dir.mkdir(exist_ok=True)

    # Create sample template
    sample_template = templates_dir / "blog-post.md"
    if not sample_template.exists():
        sample_content = """# {{ title }}

## Introduction

{{ introduction }}

## Main Content

{{ content }}

## Conclusion

{{ conclusion }}

---
*Generated with Agent Ghostwriter*
"""
        with open(sample_template, "w", encoding="utf-8") as f:
            f.write(sample_content)
        print(f"📝 Created sample template: {sample_template}")

    print("\n🎉 Development environment setup complete!")
    print("\n📋 Next steps:")
    print("  1. Run 'poetry run agent-ghostwriter --help' to see available commands")
    print("  2. Run 'poetry run pytest' to run tests")
    print("  3. Run 'poetry run black .' to format code")
    print("  4. Start developing!")


if __name__ == "__main__":
    main()
