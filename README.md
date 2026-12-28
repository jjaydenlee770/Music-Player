# Audio Player

A drag-and-drop music player made with Python.



## Features
- Drag songs into the window to add them
- Play, pause, next and volume
- Shows the song name, and the album cover for FLAC files
- Plays FLAC, MP3, OPUS, AIFF, AIF and WAV

## How to run it
1. Install Python 3

   https://www.python.org/downloads/
   
3. Install the libraries:
   ```bash 
   py -m pip install PySide6 
   py -m pip install sounddevice
   py -m pip install soundfile
   py -m pip install mutagen
   ```

   or

   ```bash 
   pip install PySide6 
   pip install sounddevice
   pip install soundfile
   pip install mutagen
   ```
   
  
4. Start the app: `py ui.py`

## Files
- `ui.py`: the window, buttons and layout
- `style.qss`: colours and fonts
- `audio_player.py`: plays the music



## Example on Windows OS

<img width="507" height="333" alt="{8997B87B-03F1-4254-98FE-BA77F030834E}" src="https://github.com/user-attachments/assets/94c02141-70c4-475f-bd0a-0eae6619ac69" />


## Example on Apple OS

Coming soon
