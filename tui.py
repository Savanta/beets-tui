import curses
from beets_backend import BeetsBackend

def main(stdscr):
    curses.curs_set(0)
    stdscr.clear()
    backend = BeetsBackend()
    artists = backend.list_artists()
    albums = backend.list_albums()
    items = backend.list_items()
    max_rows = curses.LINES - 4
    offset = 0
    selected = 0
    selected_items = set()
    def redraw():
        stdscr.clear()
        stdscr.addstr(0, 0, "Beets TUI - press 'q' to quit")
        stdscr.addstr(1, 0, "[ ] Artists        | Albums            | Tracks")
        stdscr.hline(2, 0, '-', curses.COLS)
        if items and any('Error' in x for x in items):
            stdscr.addstr(4, 0, items[0])
        elif not items:
            stdscr.addstr(4, 0, "No tracks in beets library or cannot connect to beets!")
        else:
            for idx in range(max_rows):
                i = offset + idx
                artist = artists[i] if i < len(artists) else ''
                album = albums[i] if i < len(albums) else ''
                item = items[i] if i < len(items) else ''
                marker = '[x]' if i in selected_items else '[ ]'
                if i == selected:
                    stdscr.attron(curses.A_REVERSE)
                stdscr.addstr(3+idx, 0, f"{marker} {artist[:15]:15} | {album[:15]:15} | {item[:40]:40}")
                if i == selected:
                    stdscr.attroff(curses.A_REVERSE)
        stdscr.refresh()

    redraw()
    while True:
        key = stdscr.getch()
        if key == ord(' '):
            # Select/deselect track
            if selected in selected_items:
                selected_items.remove(selected)
            else:
                selected_items.add(selected)
            redraw()
        if key == ord('q'):
            break
        elif key == ord('/'):
            curses.echo()
            stdscr.addstr(curses.LINES-2, 0, 'Search: ')
            search_query = stdscr.getstr(curses.LINES-2, 8, 40).decode('utf-8')
            curses.noecho()
            items = backend.search(search_query)
            artists = backend.list_artists()
            albums = backend.list_albums()
            offset = 0
            selected = 0
            redraw()
        elif key in [curses.KEY_DOWN, ord('j')]:
            if selected < min(len(items), len(artists), len(albums)) - 1:
                selected += 1
                if selected - offset >= max_rows:
                    offset += 1
            redraw()
        elif key in [curses.KEY_UP, ord('k')]:
            if selected > 0:
                selected -= 1
                if selected < offset:
                    offset -= 1
            redraw()
        elif key == curses.KEY_NPAGE:  # PgDn
            selected = min(selected + max_rows, min(len(items), len(artists), len(albums)) - 1)
            offset = min(offset + max_rows, max(0, min(len(items), len(artists), len(albums)) - max_rows))
            redraw()
        elif key == curses.KEY_PPAGE:  # PgUp
            selected = max(selected - max_rows, 0)
            offset = max(offset - max_rows, 0)
            redraw()
        elif key == curses.KEY_HOME:
            selected = 0
            offset = 0
            redraw()
        elif key == curses.KEY_END:
            selected = min(len(items), len(artists), len(albums)) - 1
            offset = max(0, selected - max_rows + 1)
            redraw()
        elif key == ord('a'):
            # Bulk edit artists
            if selected_items:
                curses.echo()
                stdscr.addstr(curses.LINES-2, 0, 'New artist for selected: ')
                new_artist = stdscr.getstr(curses.LINES-2, 29, 40).decode('utf-8')
                curses.noecho()
                for i in selected_items:
                    item_id = items[i].split()[0] if items and len(items[i].split()) > 0 else ''
                    if item_id:
                        backend.edit_item(item_id, 'artist', new_artist)
                stdscr.addstr(curses.LINES-3, 0, f'Changed artist to {new_artist} for {len(selected_items)} tracks')
                items = backend.list_items()
                artists = backend.list_artists()
                albums = backend.list_albums()
                redraw()
        elif key == ord('e'):
            curses.echo()
            stdscr.addstr(curses.LINES-2, 0, 'Field to edit (e.g. title): ')
            field = stdscr.getstr(curses.LINES-2, 27, 20).decode('utf-8')
            stdscr.addstr(curses.LINES-1, 0, f'New value for {field}: ')
            value = stdscr.getstr(curses.LINES-1, 22, 40).decode('utf-8')
            curses.noecho()
            item_id = items[selected].split()[0] if items and len(items[selected].split()) > 0 else ''
            if item_id:
                result = backend.edit_item(item_id, field, value)
                stdscr.addstr(curses.LINES-3, 0, f'Changed {field} to {value} for {item_id}')
                items = backend.list_items()
                redraw()
        elif key == ord('d'):
            item_id = items[selected].split()[0] if items and len(items[selected].split()) > 0 else ''
            if item_id:
                result = backend.remove_item(item_id)
                stdscr.addstr(curses.LINES-3, 0, f'Removed {item_id}')
                items = backend.list_items()
                artists = backend.list_artists()
                albums = backend.list_albums()
                if selected >= len(items):
                    selected = max(0, len(items)-1)
                redraw()
        elif key == ord('p'):
            item_id = items[selected].split()[0] if items and len(items[selected].split()) > 0 else ''
            if item_id:
                path = backend.get_item_path(item_id)
                if path:
                    import subprocess
                    subprocess.Popen(['mpv', path])
                    stdscr.addstr(curses.LINES-3, 0, f'Playing: {path}')
                else:
                    stdscr.addstr(curses.LINES-3, 0, 'File path not found')
                stdscr.refresh()
        elif key == ord('i'):
            curses.echo()
            stdscr.addstr(curses.LINES-2, 0, 'Enter file path to import: ')
            file_path = stdscr.getstr(curses.LINES-2, 30, 100).decode('utf-8')
            curses.noecho()
            result = backend.import_file(file_path)
            stdscr.addstr(curses.LINES-3, 0, f'Import: {result[:curses.COLS-8]}')
            items = backend.list_items()
            artists = backend.list_artists()
            albums = backend.list_albums()
            redraw()
        elif key == ord('s'):
            stats = backend.get_stats()
            stdscr.addstr(curses.LINES-3, 0, f'Statistics: {stats}')
            stdscr.refresh()
