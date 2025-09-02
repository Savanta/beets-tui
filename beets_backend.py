# Backend for beets communication
import subprocess

class BeetsBackend:
    def __init__(self, beets_cmd='beet'):
        self.beets_cmd = beets_cmd
    def import_file(self, file_path):
        try:
            result = subprocess.run([self.beets_cmd, 'import', file_path], capture_output=True, text=True)
            return result.stdout
        except Exception as e:
            return f'Import error: {e}'
    def get_item_path(self, item_id):
        try:
            result = subprocess.run([self.beets_cmd, 'list', '-f', '$path', item_id], capture_output=True, text=True)
            return result.stdout.strip()
        except Exception as e:
            return f'Path fetch error: {e}'
    def list_items(self):
        try:
            result = subprocess.run([self.beets_cmd, 'list'], capture_output=True, text=True)
            return result.stdout.splitlines()
        except Exception as e:
            return [f'Track fetch error: {e}']
    def list_artists(self):
        try:
            result = subprocess.run([self.beets_cmd, 'list', '-f', '$artist', '-a'], capture_output=True, text=True)
            return sorted(set(result.stdout.splitlines()))
        except Exception as e:
            return [f'Artist fetch error: {e}']
    def list_albums(self):
        try:
            result = subprocess.run([self.beets_cmd, 'list', '-f', '$album', '-a'], capture_output=True, text=True)
            return sorted(set(result.stdout.splitlines()))
        except Exception as e:
            return [f'Album fetch error: {e}']
    def search(self, query):
        try:
            result = subprocess.run([self.beets_cmd, 'list', query], capture_output=True, text=True)
            return result.stdout.splitlines()
        except Exception as e:
            return [f'Search error: {e}']
    def edit_item(self, item_id, field, value):
        try:
            result = subprocess.run([self.beets_cmd, 'modify', f'{field}={value}', item_id], capture_output=True, text=True)
            return result.stdout
        except Exception as e:
            return f'Edit error: {e}'
    def remove_item(self, item_id):
        try:
            result = subprocess.run([self.beets_cmd, 'remove', item_id], capture_output=True, text=True)
            return result.stdout
        except Exception as e:
            return f'Remove error: {e}'
    def get_stats(self):
        try:
            tracks = len(self.list_items())
            albums = len(self.list_albums())
            artists = len(self.list_artists())
            return f'Tracks: {tracks}, Albums: {albums}, Artists: {artists}'
        except Exception as e:
            return f'Statistics error: {e}'
