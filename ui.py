from PySide6.QtWidgets import QApplication, QPushButton, QWidget, QVBoxLayout, QSlider, QLabel, QHBoxLayout, QListWidget, QComboBox
from PySide6.QtCore import Qt, QTimer
import audio_player
from pathlib import Path
from PySide6.QtGui import QPixmap, QIcon
import mutagen


audio_check_file = [".mp3", ".flac", ".wav", ".ogg", ".opus", ".aiff", ".aif"]


def paused():
    audio_player.toggle_pause()
    if audio_player.is_paused:
        button.setText("Play")
    else:
        button.setText("Pause")

def audio_name():
      if audio_player.selected_song == -1:
            return "Please drop a song"
      path = audio_player.song_list[audio_player.selected_song]
      return Path(path).stem

def album_cover():
      if audio_player.selected_song == -1:
            return QPixmap()
      path = audio_player.song_list[audio_player.selected_song]
      song = mutagen.File(path)
      picture = getattr(song, "pictures", None)
      cover = QPixmap()
      if picture:
            cover.loadFromData(picture[0].data)
            cover = cover.scaled(200, 200, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
      return cover
            

def next_clicked():
      audio_player.next_song()
      song_label.setText(audio_name())
      cover_label.setPixmap(album_cover())
      window.setWindowTitle(audio_name())
      song_panel.setCurrentRow(audio_player.selected_song)

def song_clicked(item): #for panel
      row = song_panel.row(item)
      audio_player.selected_song = row - 1
      next_clicked()



def time_stamp(sec):
      minutes = int(sec // 60)
      left_over = int(sec % 60)
      return f"{minutes}:{left_over:02d}"

def update_time_stamp():
      if audio_player.stream == None:
            return
      current = audio_player.position / audio_player.fs #sample rate into sec for the time played rn
      total = len(audio_player.data) / audio_player.fs # sample rate into sec for the whole song
      time_label.setText(time_stamp(current) + " / " + time_stamp(total))
     
      #the bar
      progress_bar.setRange(0, int(total))
      progress_bar.setValue(int(current))
      if current >= total:
            next_clicked()



#add file part
def drag(event):
       if event.mimeData().hasUrls():
                    event.acceptProposedAction()

def check(event):
      
      for url in event.mimeData().urls():
            path = url.toLocalFile()
            audio_check = Path(path).suffix.lower()
            if audio_check in audio_check_file:
                  audio_player.add_song(path)
                  song_panel.addItem(Path(path).stem)
                  print("success")
      if audio_player.selected_song == -1:
            next_clicked()


def device_clicked(index):
      data = devices_ui.itemData(index)
      audio_player.set_device_current(data)

def muted():
      audio_player.set_volume(0)

def unmute():
      audio_player.set_volume(volume_slide.value())


app = QApplication([])

app.setStyleSheet((Path(__file__).parent / "style.qss").read_text())
window = QWidget()
window.setWindowTitle("Music Player")

#window layout
main_row = QHBoxLayout(window)
song_panel = QListWidget()  #song list
main_row.addWidget(song_panel) #add song list to mainwidget
song_panel.itemClicked.connect(song_clicked)
layout = QVBoxLayout()
main_row.addLayout(layout) #add the layout to the main widget

top_row = QVBoxLayout()
cover_label = QLabel()
cover_label.setPixmap(album_cover())
song_label = QLabel(audio_name())
song_label.setWordWrap(True)

cover_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
song_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

top_row.addWidget(cover_label)
top_row.addWidget(song_label)
layout.addLayout(top_row)




# TRY NOT TO TOUCH THIS PART. ITS KINDA THE UI SO I WOULDNT RECOMMEND TOUCHING THIS thing
#pause and unpause

time_label = QLabel("0:00 / 0:00")
layout.addWidget(time_label)

progress_bar = QSlider(Qt.Orientation.Horizontal)
layout.addWidget(progress_bar)
progress_bar.sliderMoved.connect(audio_player.seek)
progress_bar.sliderPressed.connect(muted)
progress_bar.sliderReleased.connect(unmute)


timer = QTimer()
timer.timeout.connect(update_time_stamp)
timer.start(500)

button = QPushButton("Pause")
button.clicked.connect(paused)
layout.addWidget(button)


#next button
next_button = QPushButton("Next")
next_button.clicked.connect(next_clicked)
layout.addWidget(next_button)

#volume
volume_label = QLabel("Volume")
layout.addWidget(volume_label)
volume_slide = QSlider(Qt.Orientation.Horizontal)
volume_slide.setRange(0,100)
volume_slide.setValue(50)
volume_slide.valueChanged.connect(audio_player.set_volume)
layout.addWidget(volume_slide)

devices_ui = QComboBox()
for number, name in audio_player.get_device():
      devices_ui.addItem(name, number)
devices_ui.setCurrentIndex(devices_ui.findData(audio_player.sd.default.device[1]))
layout.addWidget(devices_ui)
devices_ui.activated.connect(device_clicked)

window.setAcceptDrops(True)
window.dragEnterEvent = drag
window.dropEvent = check
window.resize(500,300)
window.show()
app.exec()

