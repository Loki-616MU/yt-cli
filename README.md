# yt-cli

Search, preview, and play YouTube videos directly from the terminal.

`yt-cli` is a lightweight command-line tool that allows users to search YouTube, browse results interactively, preview video information, and play or download videos — all without leaving the terminal.

The tool combines several powerful utilities:

- **yt-dlp** → fetches YouTube metadata and streams
- **fzf** → interactive fuzzy search interface
- **mpv** → video/audio playback
- **jq** → JSON parsing for preview data

This makes it possible to build a fast, terminal-based YouTube experience.

---

# Features

- Search YouTube from the terminal
- Interactive video selection using **fzf**
- Preview video metadata while browsing results
- Play videos directly with **mpv**
- Play **audio-only** mode
- Download videos using **yt-dlp**
- Open selected video in the browser
- Choose playback **quality**
- Adjust playback **speed**
- Maintain **search history**
- Clean CLI interface designed for Linux environments

---

# Installation

The recommended installation method is **pipx**.

`pipx` installs Python CLI applications globally but keeps dependencies isolated.

Install pipx if not installed:

```bash
sudo apt install pipx
pipx ensurepath
```

# Experience & Learning Process

Building `yt-cli` has been an incredible learning experience. This project was developed in collaboration with my friend [@naveen07-c](https://github.com/naveen07-c). 

Throughout the development process, we learned how to effectively integrate various powerful command-line utilities like `yt-dlp`, `fzf`, `mpv`, and `jq` into a single, cohesive, and interactive terminal application. It taught us a lot about handling Python packaging, subprocesses, parsing JSON data, and building a clean, user-friendly CLI experience.
