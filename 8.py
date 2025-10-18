class MediaFile:
    def __init__(self, title, duration):
        self.title = title
        self.duration = duration

    def play(self):
        pass


class AudioFile(MediaFile):
    def play(self):
        return f"Воспроизводится аудио: {self.title} ({self.duration} мин)"


class VideoFile(MediaFile):
    def play(self):
        return f"Воспроизводится видео с изображением: {self.title} ({self.duration} мин)"


class Podcast(MediaFile):
    def play(self):
        return f"Воспроизводится эпизод подкаста: {self.title} ({self.duration} мин)"


m1 = AudioFile("музыка", 3)
m2 = VideoFile("Фильм", 120)
m3 = Podcast("История технологий", 45)

print(m1.play())
print(m2.play())
print(m3.play())