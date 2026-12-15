# [Pokedex]

A brief one- or two-sentence description of what this program does.
Pokedex CLI is a python app that retrieves Pokemon data from the PokeAPI. It allows users to browse and search pokemon from the terminal. The program fetches data from an online API, parses a JSON list into a list of dictionaries. and provides a simple menu-driven interface for interaction.
This project additionally generates a bar chart showing the heights of the Pokemon loaded in the Pokedex from the the PokeAPI.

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

- 1. View all Pokemon
Displays all pokemon from the API in a formatted list
- 2. Search for a Pokemon
Allows the user to search a Pokemon by name. If the Pokemon is found, the program displays its name and API URL.
- 3. View Pokemon Statistics
Displays the current number of Pokemon currently in the Pokedex, average height, and tallest Pokemon.
- 4. Tallest Pokemon
Display the tallest Pokemon in the dataset.
- 5. Height Chart
Generate and save a Pokemon height visualization chart.
- 6. Exit
Exit the program.


## Option A Extention
This project completes the Option A: Visualization extension by generating a bar chart of Pokemon heights using Matplotlib. The chart highlights the tallest Pokemon, displays the chart creation date, and is saved as 'pokemon_heights_png. [video link.https://www.loom.com/share/6f102ef5df764c9d963c5f0cafba83be]

## Visualization
The chart is automatically saved as 'pokemon_heights.png' when the user selects the Height Chart option from the menu.
The chart highlights the tallest Pokemon in red and displays all other Pokemon in blue. Making it easy to compare heights and quickly identify the tallest Pokemon in the dataset.
The bar chart was chosen because it clearly compares numerical values across multiple categories. The visualization provides a quick visual summary of height differences that would be harder to see from text alone.  