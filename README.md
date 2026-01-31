# 🎵 Spotty: Spotify Terminal CLI

A sleek and powerful Python command-line interface to control your Spotify playback with style.

## 🚀 Features

- **Instant Playback**: Search and play tracks, albums, or playlists directly from your terminal.
- **Full Control**: Play, pause, skip, and adjust volume with simple commands.
- **Beautiful Status**: View what's playing with a rich terminal interface.
- **Easy Setup**: Minimal configuration with `.env` file.

## 🛠 Setup

### 1. Spotify Developer Dashboard
To use this tool, you need to create a Spotify Application:
1. Go to the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard).
2. Create a new App.
3. In the settings, add `http://localhost:8888/callback` as a **Redirect URI**.
4. Copy your **Client ID** and **Client Secret**.

### 2. Configure Environment
Rename `.env.example` to `.env` and fill in your credentials:
```bash
cp .env.example .env
```

### 3. Install Dependencies
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 🎮 Usage

Remember to activate the virtual environment before running the tool:
```bash
source venv/bin/activate
python terminal-spotify.py --help
```

### Basic Commands
- **Play a song**: `python terminal-spotify.py play "Bohemian Rhapsody"`
- **Pause**: `python terminal-spotify.py pause`
- **Next Track**: `python terminal-spotify.py next`
- **Previous Track**: `python terminal-spotify.py prev`
- **Set Volume**: `python terminal-spotify.py volume 75`
- **Current Status**: `python terminal-spotify.py status`
- **Search**: `python terminal-spotify.py search "Daft Punk"`

## 🎨 Cool Terminal Experience
Powered by `rich`, Spotty provides a vibrant and modern terminal experience with colored output and progress bars.
