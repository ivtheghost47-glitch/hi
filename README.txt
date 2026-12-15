HINGLISH STUDIO (Windows)

WHAT IT DOES
- Transcribes Hindi audio/video using Whisper.
- Exports an SRT subtitle file beside the original media.
- Output can be Hindi (Devanagari) or Roman Hinglish.
- Runs locally; no Creative Cloud account is needed.

YOUR PC
- Designed for Windows 10/11, 64-bit.
- Ryzen 5 3400G + 16 GB RAM: start with the BASE model.
- SMALL can be more accurate but will take longer.
- First run downloads the model; later runs can work offline.

SETUP
1. Install Python 3.11 64-bit from python.org. During setup, enable "Add Python to PATH".
2. Extract this ZIP to a normal folder (not inside Program Files).
3. Double-click INSTALL_AND_BUILD.bat and wait. The first setup downloads dependencies.
4. When finished, open dist\HinglishStudio\HinglishStudio.exe.
5. Keep the entire dist\HinglishStudio folder together.

NOTES
- This package contains the app source and a Windows build script, not a precompiled EXE.
- Roman Hinglish is automatic transliteration, so names, slang and code-switching may need manual correction.
- For best Hindi recognition, choose Hindi speech and use a clear audio track.


OPTION: BUILD A PRECOMPILED EXE USING GITHUB (NO PYTHON ON YOUR PC)
1. Create/sign in to a GitHub account.
2. Create a new PUBLIC repository named HinglishStudio.
3. Upload the contents of this project ZIP to the repository (including the hidden .github folder).
4. Open the repository's Actions tab.
5. Select "Build Hinglish Studio for Windows" and click "Run workflow".
6. When the workflow finishes successfully, open its run and download the
   "HinglishStudio-Windows-x64" artifact.
7. Extract it; it contains HinglishStudio.exe.

This builds the Windows executable on a Windows runner. It is not built or tested
until you run the workflow. Windows may show SmartScreen for an unsigned app.
