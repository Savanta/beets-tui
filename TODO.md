# TODO - Beets TUI

## Beets integration
- [x] Use beets library as backend
- [x] Handle communication with beets database

## Ncurses interface
- [x] Main screen: three columns: artists, albums, tracks
- [x] Status bar: commands, messages, key hints
- [x] Details window: show track/album details
- [x] Edit window: edit track/album metadata
- [x] Search window: filter by title, artist, album

## Keyboard handling
- [x] Navigation (arrows, PgUp/PgDn, Home/End)
- [x] Quit ('q')
- [x] Search ('/')
- [x] Edit ('e')
- [x] Delete ('d')
- [x] Play ('p')
- [x] Select with space
- [x] Bulk edit artists ('a')

## Beets features
- [x] Browse library
- [x] Search tracks/albums
- [x] Edit track/album metadata
- [x] Delete tracks/albums
- [x] Play tracks
- [x] Bulk edit artists (merge) for selected tracks/albums
- [x] Import new files
- [x] Show library statistics

## Modularity
- [x] Split code into modules: ncurses, backend, keyboard, logic

## Tests
- [x] Unit tests for backend and logic

## Documentation
- [x] Key handling, features, and configuration in README

## Extensions
- [x] Beets plugin support (e.g. lyrics, duplicates, fetchart)
- [x] Filter/edit other fields (album, genre, year)
- [x] Better error handling and messages
- [x] Album cover preview (if terminal supports graphics)
- [x] Export/import settings
- [x] Integration with external players
- [x] TUI configuration mode

## Settings
- [x] Music path
- [x] Import path
- [x] Beets path
