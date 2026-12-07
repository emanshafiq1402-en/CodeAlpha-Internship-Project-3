import glob, os, shutil
import kagglehub

path = kagglehub.dataset_download("soumikrakshit/classical-music-midi")
print("Downloaded to:", path)

os.makedirs("midi_data", exist_ok=True)
files = glob.glob(os.path.join(path, "**", "*.mid*"), recursive=True)
for f in files[:50]:  # only 50 songs, so training stays fast
    new_name = os.path.basename(os.path.dirname(f)) + "_" + os.path.basename(f)
    shutil.copy(f, os.path.join("midi_data", new_name))
print("Copied", min(len(files), 50), "files into midi_data")