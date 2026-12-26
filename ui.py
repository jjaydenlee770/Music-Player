from PySide6.QtWidgets import QApplication, QPushButton, QWidget, QVBoxLayout, QSlider, QLabel, QHBoxLayout
from PySide6.QtCore import Qt, QTimer
import audio_player
from pathlib import Path
from PySide6.QtGui import QPixmap
import mutagen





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
            cover = cover.scaled(120, 120, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
      return cover
            

def next_clicked():
      audio_player.next_song()
      song_label.setText(audio_name())
      cover_label.setPixmap(album_cover())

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
      if current >= total:
            next_clicked()



#add file part
def drag(event):
       if event.mimeData().hasUrls():
                    event.acceptProposedAction()

def check(event):
      for url in event.mimeData().urls():
            path = url.toLocalFile()
            audio_player.add_song(path)
            print("success")
      if audio_player.selected_song == -1:
            next_clicked()

app = QApplication([])
app.setStyleSheet((Path(__file__).parent / "style.qss").read_text())
window = QWidget()
layout = QVBoxLayout(window)

top_row = QHBoxLayout()
cover_label = QLabel()
cover_label.setPixmap(album_cover())
song_label = QLabel(audio_name())
song_label.setWordWrap(True)
top_row.addWidget(cover_label)
top_row.addWidget(song_label)
layout.addLayout(top_row)


#pause and unpause

time_label = QLabel("0:00 / 0:00")
layout.addWidget(time_label)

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
volume_slide = QSlider(Qt.Orientation.Horizontal)
volume_slide.setRange(0,100)
volume_slide.setValue(50)
volume_slide.valueChanged.connect(audio_player.set_volume)
layout.addWidget(volume_slide)

window.setAcceptDrops(True)
window.dragEnterEvent = drag
window.dropEvent = check
window.resize(500,300)
window.show()
app.exec()

