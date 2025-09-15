# Deployment Guide for Interview Corvus

This guide explains how to deploy the Interview Corvus application as a standalone executable for Windows, macOS, and Linux.

## Prerequisites

1. **Python 3.11-3.13**: Ensure you have Python in this version range installed.
2. **Poetry**: Install Poetry for dependency management.
   ```bash
   curl -sSL https://install.python-poetry.org | python3 -
   ```
   Or follow the installation instructions at: https://python-poetry.org/docs/#installation

## Setup and Build Process

### 1. Install Dependencies

Navigate to the project root directory and install all dependencies:

```bash
cd interview-corvus
poetry install
```

This will install all runtime dependencies and development tools including PyInstaller.

### 2. Build the Application

The project includes a `build.py` script that uses PyInstaller to create standalone executables.

#### Build for Current OS

To build for your current operating system:

```bash
poetry run python build.py
```

#### Build for Specific OS

You can also specify a target OS:

```bash
# For Windows
poetry run python build.py windows

# For macOS
poetry run python build.py macos

# For Linux
poetry run python build.py linux
```

### 3. Build Output

After successful build, the distributable files will be created in the `dist/` directory:

- **Windows**: `Interview_Corvus-{version}-Windows.zip`
- **macOS**: `Interview_Corvus-{version}-macOS.dmg`
- **Linux**: `Interview_Corvus-{version}-Linux.tar.gz`

## Distribution

### For End Users

1. **Windows**: Distribute the `.zip` file. Users can extract it and run `Interview Corvus.exe`
2. **macOS**: Distribute the `.dmg` file. Users can mount it and drag the app to Applications
3. **Linux**: Distribute the `.tar.gz` file. Users can extract it and run the executable

### Additional Distribution Options

- **GitHub Releases**: Upload the built archives to GitHub releases for easy distribution
- **Package Managers**: Consider creating packages for Chocolatey (Windows), Homebrew (macOS), or Snap/Flatpak (Linux)
- **Website**: Host downloads on your website or project page

## Troubleshooting

### Common Issues

1. **PyInstaller not found**: Ensure you run commands with `poetry run` or activate the virtual environment
2. **Missing dependencies**: Run `poetry install` to ensure all dependencies are installed
3. **Build fails**: Check that you're using Python 3.11-3.13 and all system requirements are met

### System Requirements for Building

- **Windows**: Visual Studio Build Tools (for some dependencies)
- **macOS**: Xcode Command Line Tools
- **Linux**: Standard development tools (gcc, etc.)

## Advanced Options

### Custom Build Configuration

The `build.py` script can be modified to:
- Add additional data files
- Include/exclude specific modules
- Customize the executable icon
- Add version information

### Continuous Integration

Consider setting up CI/CD pipelines (GitHub Actions, GitLab CI) to automatically build releases for multiple platforms when you push tags.

## Support

If you encounter issues during deployment, check:
1. The build output for error messages
2. Ensure all dependencies are correctly installed
3. Verify your Python version meets the requirements
4. Check that the `resources` directory exists (created automatically if missing)
