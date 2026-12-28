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

<img width="667" height="494" alt="{4098F7C5-488A-4612-83D4-08DF381EE441}" src="https://github.com/user-attachments/assets/b81fbba4-39ae-4d05-969d-2911e589584e" />



## Example on Apple OS

Coming soon
