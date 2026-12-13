# [Pokedex]

A brief one- or two-sentence description of what this program does.
Pokedex CLI is a python app that retrieves Pokemon data from the PokeAPI. It allows users to browse and search pokemon from the terminal. The program fetches data from an online API, parses a JSON list into a list of dictionaries. and provides a simple menu-driven interface for interaction.

## API

This project uses the [PokeAPI](https://PokeAPI.co) API.

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/jaidxnxv-sys/python-intro-final-project.git
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python main.py
```

Describe what happens when the program runs — what prompt(s) appear and what the user can do.

## CLI Interactions

Describe each interaction your CLI supports. For example:
- 1. View all Pokemon
Displays all pokemon from the API in a formatted list
- 2. Search for a Pokemon
Allows the user to search a Pokemon by name. If the Pokemon is found, the program displays its name and API URL.
- 3. Count Pokemon
Displays the current number of Pokemon currently in the Pokedex.
- 4. Exit Program
Closes the app.