# Running the pipeline in WSL2 on the RTX 5090 laptop

Siddhant's setup from 24 Nov: Windows 11, Ubuntu in WSL2, and the old native Ubuntu partition (photos, run folders, built tools under `~/namma`) mounted into WSL. The pipeline itself is unchanged: it is the Ubuntu pipeline (`setup/ubuntu.sh`).

## On Siddhant's laptop (24 Nov): the partition cannot be mounted

The old Ubuntu partition is partition 5 of the same NVMe disk that Windows boots from. `wsl --mount` attaches a whole physical disk to the WSL VM, which is impossible for the disk Windows runs on. So instead:

- Ubuntu 24.04 runs in WSL2 with a fresh setup (`bash setup/ubuntu.sh`, tools under `~/namma/work` on the WSL disk).
- Data that only lives on the old partition is shared once by booting into Ubuntu and running `setup/share_from_ubuntu.sh`, which uploads the per-floor scenes (release `scenes-floors-1113`) and the 640 photos (release `photos-hostel1`). WSL then downloads them with `gh release download`.

The steps below are for a laptop where the Ubuntu install is on a second disk.

## Mount the old Ubuntu partition (second disk only)

In an administrator PowerShell:

```powershell
wsl --list --verbose                      # Ubuntu-24.04 (or similar) on version 2
GET-CimInstance -query "SELECT * from Win32_DiskDrive"   # find the disk, e.g. \\.\PHYSICALDRIVE1
wsl --mount \\.\PHYSICALDRIVE1 --partition 3 --type ext4  # use the Ubuntu partition number
```

It appears in WSL under `/mnt/wsl/PHYSICALDRIVE1p3/`. It stays mounted until Windows restarts; mount it again after a restart.

## GPU and tools

- `nvidia-smi` inside WSL must show the RTX 5090. Use the Windows NVIDIA driver; do not install a Linux driver inside WSL.
- CUDA toolkit 12.8 inside WSL: the WSL-Ubuntu package (`cuda-toolkit-12-8`), not the full `cuda` metapackage.
- The Python env and COLMAP built on the native install have absolute paths under `/home/<user>/namma`. Either:
  - make the same path exist in WSL: `ln -s /mnt/wsl/PHYSICALDRIVE1p3/home/<user>/namma /home/<user>/namma` (same user name), then test them; or
  - if they fail to run, rebuild inside WSL with `bash setup/ubuntu.sh` (COLMAP and gsplat compile for the 5090; about an hour).
- Keep photos and run folders on a Linux file system (the mounted partition or the WSL disk), never under `/mnt/c`: Windows-drive access from WSL is many times slower.

## Check it works

```bash
cd ~/namma/namma-space && git switch round2 && git pull --rebase origin round2
PY=~/namma/work/env/bin/python
$PY -c "import torch, gsplat; from gsplat import csrc; print(torch.cuda.get_device_name(0), gsplat.__version__)"
$PY pipeline/run.py --images test/photos --id sample --name Sample --steps 2000
```

The last command must finish with "Done" and print held-out quality. Write the result and minutes per stage in `team/STATUS.md`.

## Viewer from WSL

`cd viewer && npm ci && npm run dev -- --host` and open the printed address in a Windows browser.
