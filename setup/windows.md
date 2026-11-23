# Setup on Windows 11 with an NVIDIA GPU

The pipeline runs on Windows the same as on Ubuntu (Abhinav's laptop runs it on an RTX 4050). Everything goes into `work\` next to the repository. Use short paths without spaces, for example `C:\namma\namma-space` and `C:\namma\work`.

## 1. Install once

- NVIDIA driver, recent (570 or newer for an RTX 5090).
- Python 3.12 (python.org, tick "Add to PATH").
- Node.js 22 LTS.
- Git and GitHub CLI (`gh auth login`).
- Only if you must build gsplat yourself: CUDA Toolkit 12.8 and Visual Studio 2022 Build Tools with "Desktop development with C++". The prebuilt wheel below avoids this.

## 2. Repository and Python environment

```powershell
mkdir C:\namma; cd C:\namma
gh repo clone mcarkade/namma-space; cd namma-space; git switch round2
py -3.12 -m venv ..\work\env
..\work\env\Scripts\python -m pip install -U pip
..\work\env\Scripts\pip install torch==2.8.0 torchvision==0.23.0 --index-url https://download.pytorch.org/whl/cu128
gh release download tools-windows --pattern "gsplat-*.whl" --dir ..\work\wheels
..\work\env\Scripts\pip install ..\work\wheels\gsplat-1.5.3-cp312-cp312-win_amd64.whl
..\work\env\Scripts\pip install -r requirements.txt
```

The gsplat wheel was built on Windows for sm_86, sm_89 and sm_120 (RTX 5090), with torch 2.8.0+cu128 and Python 3.12. It only works with exactly those versions.

## 3. COLMAP

Download `colmap-x64-windows-cuda.zip` from the COLMAP 4.2.1 release (github.com/colmap/colmap/releases/tag/4.2.1) and unzip it so that `..\work\colmap\bin\colmap.exe` exists. The pipeline finds it there (or set `NAMMA_COLMAP`).

## 4. Viewer

```powershell
cd viewer; npm ci; npm test; cd ..
```

## 5. Check it works

```powershell
..\work\env\Scripts\python -c "import torch, gsplat; from gsplat import csrc; print(torch.cuda.get_device_name(0), gsplat.__version__)"
..\work\colmap\bin\colmap.exe -h
..\work\env\Scripts\python pipeline\run.py --images test\photos --id sample --name Sample --steps 2000
```

The last command runs the whole pipeline on the 56 sample photos. It must finish with "Done" and print held-out quality. If COLMAP's GPU feature extraction fails on the RTX 5090, write it in `team/STATUS.md` with the error; Abhinav can send the COLMAP build that works on his laptop.

Commands in the README use `../work/env/bin/python`; on Windows that is `..\work\env\Scripts\python`.

## Notes

- Add `C:\namma` to Windows Defender exclusions: scanning thousands of photos and checkpoints slows every stage.
- Windows can hold files open for a moment; the pipeline retries deletes. If a stage still fails on a locked file, close Explorer windows on the run folder and rerun.
