# CodeAlpha_MusicGeneration 🎵

AI Music Generation using an LSTM (RNN) trained on MIDI files.
Built for the CodeAlpha AI Internship – Task 3.

## How it works
1. **Read** MIDI files with `music21`
2. **Convert** them into sequences of notes/chords
3. **Train** an LSTM that learns "given the last 50 notes, what comes next?"
4. **Generate** new notes one by one and save them as a `.mid` file

## Setup
```bash
# Python 3.10 or 3.11 recommended (TensorFlow works best with these)
python -m venv venv

# Windows
venv\Scripts\activate
# Mac / Linux
source venv/bin/activate

pip install -r requirements.txt
```

## Dataset
Download MIDI files (classical piano works best) and put them in `midi_data/`.
- Piano-MIDI.de (Chopin, Mozart, Beethoven)
- Kaggle: "Classical Music MIDI"
- Start with 20–50 files from ONE composer for better results.

## Run
```bash
python music_generation.py train --epochs 50
python music_generation.py generate --length 300 --temperature 1.0
```
Output: `generated_music.mid`

## Play the music
- Double-click the .mid file (Windows Media Player / VLC with soundfont), or
- Upload it to an online "MIDI to MP3" converter to get an audio file, or
- Open in MuseScore (free) to see the notes and export MP3.

## Tips
- `--temperature 0.7` → calmer, more repetitive; `1.2` → more experimental.
- No GPU? Use Google Colab (Runtime → Change runtime type → GPU).
- Slow training? Use fewer files or `--epochs 20`.

## Upload to GitHub
```bash
git init
git add .
git commit -m "Music generation project"
git branch -M main
git remote add origin https://github.com/<your-username>/CodeAlpha_MusicGeneration.git
git push -u origin main
```
(Create the empty repo named `CodeAlpha_MusicGeneration` on github.com first.)
