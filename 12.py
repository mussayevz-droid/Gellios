from abc import ABC, abstractmethod

class Lesson(ABC):
    @abstractmethod
    def start(self):
        pass


class VideoLesson(Lesson):
    def start(self):
        return "Запускается видеоурок."


class QuizLesson(Lesson):
    def start(self):
        return "Начинается тест."


class TextLesson(Lesson):
    def start(self):
        return "Открывается текстовый урок."


lessons = [VideoLesson(), QuizLesson(), TextLesson()]

for lesson in lessons:
    print(lesson.start())