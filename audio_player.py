import sounddevice as sd
import soundfile as sf

for api in sd.query_hostapis():
        if api["name"] == "Windows WASAPI":
                sd.default.device = api["default_output_device"]
                sd.default.extra_settings = sd.WasapiSettings(auto_convert=True)
#songs
song_list = []

#super importat vars DONT TOUCH
selected_song = -1
is_paused = False  

#song timestamp DONT TOUCH
position = 0
volume = 0.5


#DONT TOUCH TOO
stream = None


#NEVER TOUCH THIS
def callback(outdata, frames, time, status):
    global position
    outdata[:] = 0
    if is_paused:
               return
    chunk = data[position:position + frames] 
    outdata[:len(chunk)] = chunk * volume
    position += len(chunk)





#back end ALSO DONT TOUCH
def toggle_pause():
        global is_paused
        is_paused = not is_paused


def next_song():
        global selected_song, data, fs, position, stream
        if not song_list:
                return
        selected_song = (selected_song + 1) % len(song_list)
        new_data, new_fs = sf.read(song_list[selected_song], dtype="float32", always_2d=True)
        if stream:
            stream.close()
        data = new_data
        fs =new_fs
        position = 0

        stream = sd.OutputStream(samplerate=fs, channels=data.shape[1], callback=callback)
        stream.start()


def set_volume(value):
        global volume
        volume = value / 100

def add_song(path):
       song_list.append(path)


#audio switch area

def get_device():
       api = sd.query_devices(kind = "output")["hostapi"]
       devices = []
       for number, device in enumerate(sd.query_devices()):
              if device["hostapi"] == api and device["max_output_channels"] > 0:
                     devices.append((number, device["name"]))
       return devices

def set_device_current(number):
       global stream  #current song
       sd.default.device = number
       if stream:
              stream.close()
              stream = sd.OutputStream(samplerate=fs, channels=data.shape[1], callback=callback)
              stream.start()

def seek(seconds):
       global position
       if stream:
        position = int(seconds * fs)
        