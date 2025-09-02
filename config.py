import os

class Config:
    def __init__(self):
        self.music_path = os.getenv('BEETS_MUSIC_PATH', '/path/to/music')
        self.import_path = os.getenv('BEETS_IMPORT_PATH', '/path/to/import')
        self.beets_cmd = os.getenv('BEETS_CMD', 'beet')

    def set_music_path(self, path):
        self.music_path = path

    def set_import_path(self, path):
        self.import_path = path

    def set_beets_cmd(self, cmd):
        self.beets_cmd = cmd
