## Packaging Commands

Run all commands from the project root (the folder containing `pyproject.toml`).

### Windows Command Prompt (cmd)

```bat
:: 1. Create and activate the build environment
python -m venv .venv-build
.venv-build\Scripts\activate.bat

:: 2. Install the build tool
python -m pip install --upgrade pip build

:: 3. Build the source distribution (.tar.gz) and wheel (.whl)
python -m build

:: 4. List the generated artifacts
dir dist

:: 5. Leave the build environment
deactivate

:: 6. Create and activate a clean test environment
python -m venv venv-test
venv-test\Scripts\activate.bat

:: 7. Install the wheel and verify
pip install dist\movie_booking_system-1.0.0-py3-none-any.whl
pip list

:: 8. Run the installed application
movie-booking --version
movie-booking
python -m movie_booking

:: 9. (Optional) install from the source distribution instead
pip install --force-reinstall dist\movie_booking_system-1.0.0.tar.gz

:: 10. Leave the test environment
deactivate
```

### Windows PowerShell

```powershell
# 1. Create and activate the build environment
python -m venv .venv-build
.venv-build\Scripts\Activate.ps1

# 2. Install the build tool
python -m pip install --upgrade pip build

# 3. Build the source distribution (.tar.gz) and wheel (.whl)
python -m build

# 4. List the generated artifacts
dir dist

# 5. Leave the build environment
deactivate

# 6. Create and activate a clean test environment
python -m venv venv-test
venv-test\Scripts\Activate.ps1

# 7. Install the wheel and verify
pip install dist\movie_booking_system-1.0.0-py3-none-any.whl
pip list

# 8. Run the installed application
movie-booking --version
movie-booking
python -m movie_booking

# 9. (Optional) install from the source distribution instead
pip install --force-reinstall dist\movie_booking_system-1.0.0.tar.gz

# 10. Leave the test environment
deactivate
```

# Tests 

pip install pytest
pytest tests/acceptance -v

# If PowerShell blocks activation with an execution-policy error, run
# `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` first.
# (Only the cmd commands have been run for the screenshots.)