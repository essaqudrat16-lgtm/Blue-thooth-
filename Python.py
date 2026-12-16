import os
import base64
import json
import tkinter as tk
from tkinter import filedialog, messagebox

def compile_to_html_player():
    root = tk.Tk()
    root.withdraw()

    folder_path = filedialog.askdirectory(title="Select Folder Containing Your Songs")
    if not folder_path:
        return

    supported_formats = {
        '.mp3': 'audio/mpeg',
        '.wav': 'audio/wav',
        '.ogg': 'audio/ogg',
        '.m4a': 'audio/mp4'
    }

    tracks = []
    for filename in sorted(os.listdir(folder_path)):
        ext = os.path.splitext(filename)[1].lower()
        if ext in supported_formats:
            file_path = os.path.join(folder_path, filename)
            with open(file_path, "rb") as audio_file:
                encoded_audio = base64.b64encode(audio_file.read()).decode('utf-8')
                data_uri = f"data:{supported_formats[ext]};base64,{encoded_audio}"
                tracks.append({
                    "title": os.path.splitext(filename)[0],
                    "src": data_uri
                })

    if not tracks:
        messagebox.showerror("No Songs Found", "No compatible audio files (.mp3, .wav, .ogg, .m4a) were found.")
        return

    html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Portable Music Player</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: system-ui, -apple-system, sans-serif; }}
  body {{
    background: #121212;
    color: #ffffff;
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100vh;
    padding: 20px;
  }}
  .player-card {{
    background: #1e1e1e;
    border-radius: 16px;
    padding: 24px;
    width: 100%;
    max-width: 420px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.6);
  }}
  h2 {{ font-size: 1.2rem; margin-bottom: 6px; color: #1db954; }}
  #now-playing {{ font-size: 0.95rem; color: #cccccc; margin-bottom: 16px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  audio {{ width: 100%; margin-bottom: 18px; border-radius: 8px; }}
  .playlist {{ list-style: none; max-height: 280px; overflow-y: auto; border-top: 1px solid #2e2e2e; }}
  .playlist li {{
    padding: 12px 10px;
    border-bottom: 1px solid #2e2e2e;
    cursor: pointer;
    font-size: 0.9rem;
    transition: background 0.2s;
  }}
  .playlist li:hover {{ background: #2a2a2a; }}
  .playlist li.active {{ color: #1db954; font-weight: bold; background: #252525; }}
</style>
</head>
<body>

<div class="player-card">
  <h2>My Compiled Playlist</h2>
  <div id="now-playing">Select a song</div>
  <audio id="audio-player" controls></audio>
  <ul class="playlist" id="playlist"></ul>
</div>

<script>
  const tracks = {json.dumps(tracks)};
  const audio = document.getElementById('audio-player');
  const playlistEl = document.getElementById('playlist');
  const nowPlayingEl = document.getElementById('now-playing');
  let currentIndex = 0;

  function loadTrack(index, autoplay = true) {{
    currentIndex = index;
    audio.src = tracks[index].src;
    nowPlayingEl.textContent = "Playing: " + tracks[index].title;
    document.querySelectorAll('#playlist li').forEach((li, i) => {{
      li.classList.toggle('active', i === index);
    }});
    if (autoplay) audio.play();
  }}

  tracks.forEach((track, index) => {{
    const li = document.createElement('li');
    li.textContent = (index + 1) + ". " + track.title;
    li.onclick = () => loadTrack(index, true);
    playlistEl.appendChild(li);
  }});

  audio.addEventListener('ended', () => {{
    const nextIndex = (currentIndex + 1) % tracks.length;
    loadTrack(nextIndex, true);
  }});

  if (tracks.length > 0) loadTrack(0, false);
</script>

</body>
</html>
"""

    output_path = os.path.join(folder_path, "Music_Player.html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_template)

    messagebox.showinfo(
        "HTML Compiler Complete!",
        f"Compiled {len(tracks)} songs into one standalone HTML/CSS file:\n\n{output_path}"
    )

if __name__ == "__main__":
    compile_to_html_player()
