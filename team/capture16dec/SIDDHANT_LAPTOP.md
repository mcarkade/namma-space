# New SAC transfer to Siddhant’s laptop

Use a new local folder outside Git. Keep the OnePlus unlocked in File Transfer mode. Copy the **27 originals** in [phone.csv](phone.csv) by USB. The two filename columns give the phone path and Abhinav’s working name. Either name passes verification. Keep the phone originals intact.

1. Copy V05 (121123), V07 (121822), V06 (121527) and V08 (122444) first. All four are in `DCIM/Camera`.
2. Finish the camera list for **10 videos and 11 photos**. Skip deleted files. Take only the names in the manifest.
3. Copy the six listed photos from `Android/media/com.whatsapp/WhatsApp/Media/WhatsApp Images`. They end in WA0011, WA0013, WA0018, WA0021, WA0024 and WA0026 with the `.jpeg` extension.
4. From the team repo root, run the read-only check below using an existing Python 3 installation. Replace the example folder with your local copy.

```powershell
python team/capture16dec/verify_phone.py "D:\NewSAC\originals"
```

The 27 files total **2,425,860,001 bytes**. Wait for **27/27** before telling Siddhant he can unplug. Recopy any MISSING or RECOPY files. The 12 additional reference files on Abhinav’s SSD are outside this phone transfer.

## Next actions for the 5090

- Tell Abhinav the count, available storage, GPU availability and installed runtime in the private team repo. Put the reply dated in IST in [experiments.md](../experiments.md). Include exceptions by filename. Ask Siddhant before any download or installation.
- Check that the existing image and kit are available. Keep at least 40 GB free for work after copying. Keep audio, images, video, checkpoints and private links out of Git. Do not share any files from the laptop.
- V05 and V06 are complementary auditorium walks. V07 covers the outer route. V08 changes from the corridor to the hall near 02:05 and includes the stage. V01–04 and V09–10 provide context. P15 and P16 show floor 3. P07 shows lower ground.
- Wait for the input selection in [STATUS.md](../STATUS.md) before starting a venue GPU job. Keep hall and passage separate initially. The usable door opens off the side passage. The other doors were locked.
