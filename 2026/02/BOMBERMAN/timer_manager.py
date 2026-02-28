class TimerManager:
    def __init__(self, time_limit=300):
        self.limit_frames = time_limit * 60
        self.frames = self.limit_frames

    def update(self):
        if self.frames > 0:
            self.frames -= 1

    def is_time_up(self):
        return self.frames <= 0

    def get_time_string(self):
        seconds = self.frames // 60
        minutes = seconds // 60
        secs = seconds % 60
        return f"{minutes:02}:{secs:02}"

    def reset(self):
        self.frames = self.limit_frames