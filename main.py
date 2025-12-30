import time

class Timer:
    def __enter__(self):
        self.start_time = time.perf_counter()  # Точные часы (наносекунды)
        return self

    def __exit__(self, exc_type, exc_value, exc_tb):  # Необходимая запись в Python для обработки ошибок (протокол PEP 343)
        self.end_time = time.perf_counter()
        duration = self.end_time - self.start_time
        print(f"Цикл/блок кода выполнялся {duration:.4f} секунд.")  # До 4х символов после запятой


with Timer():
    for _ in range(10**7):
        pass  # Заглушка
