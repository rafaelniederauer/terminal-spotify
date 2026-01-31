import os
import sys
import argparse
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import Progress
from rich import print as rprint

# Load environment variables
load_dotenv()

CLIENT_ID = os.getenv('SPOTIPY_CLIENT_ID')
CLIENT_SECRET = os.getenv('SPOTIPY_CLIENT_SECRET')
REDIRECT_URI = os.getenv('SPOTIPY_REDIRECT_URI')

SCOPE = 'user-read-playback-state user-modify-playback-state user-read-currently-playing'

console = Console()

def get_spotify_client():
    if not CLIENT_ID or not CLIENT_SECRET or not REDIRECT_URI:
        console.print("[bold red]Error:[/bold red] Missing environment variables. Please check your .env file.")
        sys.exit(1)
        
    auth_manager = SpotifyOAuth(
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        redirect_uri=REDIRECT_URI,
        scope=SCOPE,
        open_browser=True
    )
    return spotipy.Spotify(auth_manager=auth_manager)

def show_status(sp):
    current = sp.current_playback()
    if not current:
        console.print(Panel("[yellow]No active playback found. Open Spotify on a device and start playing something![/yellow]", title="Spotify Status"))
        return

    track = current['item']
    artist_names = ", ".join([artist['name'] for artist in track['artists']])
    album_name = track['album']['name']
    track_name = track['name']
    is_playing = current['is_playing']
    status = "Playing" if is_playing else "Paused"
    
    table = Table(show_header=False, box=None)
    table.add_row("[bold cyan]Track:[/bold cyan]", track_name)
    table.add_row("[bold cyan]Artist:[/bold cyan]", artist_names)
    table.add_row("[bold cyan]Album:[/bold cyan]", album_name)
    table.add_row("[bold cyan]Status:[/bold cyan]", f"[green]{status}[/green]" if is_playing else f"[yellow]{status}[/yellow]")
    
    console.print(Panel(table, title="🎵 Currently Playing", expand=False))

def play_track(sp, query=None):
    if query:
        results = sp.search(q=query, limit=1, type='track')
        if results['tracks']['items']:
            track_uri = results['tracks']['items'][0]['uri']
            sp.start_playback(uris=[track_uri])
            console.print(f"[bold green]Playing:[/bold green] {results['tracks']['items'][0]['name']} by {results['tracks']['items'][0]['artists'][0]['name']}")
        else:
            console.print(f"[bold red]Not found:[/bold red] Could not find any track for '{query}'")
    else:
        sp.start_playback()
        console.print("[bold green]Resumed playback.[/bold green]")

def pause_playback(sp):
    sp.pause_playback()
    console.print("[bold yellow]Paused playback.[/bold yellow]")

def next_track(sp):
    sp.next_track()
    console.print("[bold blue]Skipped to next track.[/bold blue]")

def prev_track(sp):
    sp.previous_track()
    console.print("[bold blue]Back to previous track.[/bold blue]")

def set_volume(sp, volume):
    try:
        vol = int(volume)
        if 0 <= vol <= 100:
            sp.volume(vol)
            console.print(f"[bold magenta]Volume set to {vol}%[/bold magenta]")
        else:
            console.print("[bold red]Error:[/bold red] Volume must be between 0 and 100.")
    except ValueError:
        console.print("[bold red]Error:[/bold red] Volume must be a number.")

def search_tracks(sp, query):
    results = sp.search(q=query, limit=5, type='track')
    tracks = results['tracks']['items']
    
    if not tracks:
        console.print(f"[bold red]No results found for:[/bold red] {query}")
        return

    table = Table(title=f"Search Results for '{query}'")
    table.add_column("#", justify="right", style="dim")
    table.add_column("Track", style="cyan")
    table.add_column("Artist", style="magenta")
    table.add_column("Album", style="green")

    for i, track in enumerate(tracks):
        artist_names = ", ".join([artist['name'] for artist in track['artists']])
        table.add_row(str(i+1), track['name'], artist_names, track['album']['name'])

    console.print(table)
    console.print("\n(Run [bold cyan]play 'track name'[/bold cyan] to listen)")

def main():
    parser = argparse.ArgumentParser(description="Terminal Spotify: A sleek Spotify Terminal CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Status command
    subparsers.add_parser("status", help="Show current playback status")

    # Play command
    play_parser = subparsers.add_parser("play", help="Play a specific track or resume playback")
    play_parser.add_argument("query", nargs="?", help="Search query for a track to play")

    # Pause command
    subparsers.add_parser("pause", help="Pause playback")

    # Next command
    subparsers.add_parser("next", help="Skip to next track")

    # Prev command
    subparsers.add_parser("prev", help="Go back to previous track")

    # Volume command
    vol_parser = subparsers.add_parser("volume", help="Set playback volume (0-100)")
    vol_parser.add_argument("level", help="Volume level (0-100)")

    # Search command
    search_parser = subparsers.add_parser("search", help="Search for tracks")
    search_parser.add_argument("query", help="Search query")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    sp = get_spotify_client()

    try:
        if args.command == "status":
            show_status(sp)
        elif args.command == "play":
            play_track(sp, args.query)
        elif args.command == "pause":
            pause_playback(sp)
        elif args.command == "next":
            next_track(sp)
        elif args.command == "prev":
            prev_track(sp)
        elif args.command == "volume":
            set_volume(sp, args.level)
        elif args.command == "search":
            search_tracks(sp, args.query)
    except spotipy.exceptions.SpotifyException as e:
        console.print(f"[bold red]Spotify API Error:[/bold red] {e.msg}")
    except Exception as e:
        console.print(f"[bold red]Error:[/bold red] {str(e)}")

if __name__ == "__main__":
    main()
