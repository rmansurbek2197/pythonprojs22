class ProgressBar:
    def __init__(self, total):
        self.total = total
        self.current = 0

    def update(self, progress):
        self.current += progress
        self.print_progress()

    def print_progress(self):
        percent = self.current / self.total * 100
        bar = '[' + '#' * int(percent) + '-' * (100 - int(percent)) + ']'
        print(f'\r{bar} {int(percent)}%', end='')

    def finish(self):
        print('\nFinished!')

def main():
    total = 100
    progress_bar = ProgressBar(total)
    for i in range(1, total + 1):
        progress_bar.update(1)
        import time
        time.sleep(0.01)
    progress_bar.finish()

def test_progress_bar():
    total = 50
    progress_bar = ProgressBar(total)
    for i in range(1, total + 1):
        progress_bar.update(1)
        import time
        time.sleep(0.01)
    progress_bar.finish()

def multiple_bars():
    total = 100
    progress_bars = [ProgressBar(total) for _ in range(5)]
    for i in range(1, total + 1):
        for j, progress_bar in enumerate(progress_bars):
            progress_bar.update(1)
            print(f'Bar {j+1}: ', end='')
            progress_bar.print_progress()
            import time
            time.sleep(0.01)
            print('\r' + ' ' * 20, end='')
        print()
    for progress_bar in progress_bars:
        progress_bar.finish()

if __name__ == '__main__':
    main()
    test_progress_bar()
    multiple_bars()