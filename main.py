import requests
import matplotlib.pyplot as plt
import os 
from datetime import datetime

#fetch data return list
def fetch_pokemon_data(limit=20):
  pokemon_list = []

  try:
    url = f"https://pokeapi.co/api/v2/pokemon?limit={limit}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json

    for pokemon in data["results"]:

      details_response = requests.get(pokemon["url"], timeout=10)
      details_response.raise_for_status()
      details = details_response.json()

      pokemon_info = {
          "name": details["name"],
          "height": details["height"],
          "weight": details["weight"],
          "base_experience": details["base_experience"]
      }

      pokemon_list.append(pokemon_info)

    return pokemon_list

  except requests.exceptions.RequestException as e:
    print(f"Error fetching data: {e}")
    return []

#display pokemon
def display_all_pokemon(pokemon_list):
  print("\n=== Pokedex ===")

  for pokemon in pokemon_list:
    print(
        f"Name: {pokemon['name']}\n"
        f"Height: {pokemon['height']}\n"
        f"Weight: {pokemon['weight']}\n"

    )

#search pokemon
def search_pokemon(pokemon_list):
  search_name = input("Enter Pokemon: ")

  for pokemon in pokemon_list:

    if pokemon["name"] == search_name:
      

      print("\nPokemon Found!")
      print(f"Name: {pokemon['name'].title()}")
      print(f"Height: {pokemon['height']}")
      print(f"Weight: {pokemon['weight']}")
      print(f"Base Experience: {pokemon['base_experience']}")
    return

  print(f"Pokemon not found.")

#tallest pokemon
def show_tallest_pokemon(pokemon_list):
  tallest = max(pokemon_list, key=lambda x: x["height"])

  print("=== Tallest Pokemon ===")
  print(f"Name: {tallest['name'].title()}")
  print(f"Height: {tallest['height']}")

#height chart
def create_height_chart(pokemon_list):
  names = [pokemon["name"].title() for pokemon in pokemon_list]
  heights = [pokemon["height"] for pokemon in pokemon_list]

  tallest_height = max(heights)

  colors = []

  for height in heights:
    if height == tallest_height:
      colors.append("red")
    else:
      colors.append("skyblue")

  plt.figure(figsize=(12, 6))

  plt.bar(names, heights, color=colors)

  plt.title("Pokemon Heights")
  plt.xlabel("Pokemon")
  plt.ylabel("Height")

  plt.xticks(rotation=45)
  plt.tight_layout()

  #chart date
  chart_date = datetime.now().strftime("%m/%d/%Y")
  plt.figtext(
    0.01, 0.01,
    f"Chart created: {chart_date}",
    fontsize=9,
    ha="left"
  )
  
  #save chart as png
  filename = "pokemon_heights.png"
  plt.savefig(filename)

  print(f"\nChart saved as: {filename}")

  plt.show()

#diplay
def display_statistics(pokemon_list):
  tallest = max(pokemon_list, key=lambda pokemon: pokemon["height"])

  average_height = (
      sum(pokemon["height"] for pokemon in pokemon_list)
      / len(pokemon_list)
  )

  print("=== Statistics ===")
  print(f"Total Pokemon Loaded: {len(pokemon_list)}")
  print(
      f"Tallest Pokemon: "
      f"{tallest['name'].title()} ({tallest['height']})"
  )
  print(f"Average Height: {average_height:.2f}")

#cli
def display_menu():

  print("=== Pokemon Data Explorer ===")
  print("1. Display All Pokemon")
  print("2. Search Pokemon")
  print("3. Statistics")
  print("4. Tallest Pokemon")
  print("5. Height Chart")
  print("6. Exit")

def main():
  print("Loading Data...\n")

  pokemon_list = fetch_pokemon_data(20)

  if not pokemon_list:
    print("Failed to load Data.")
    return

  while True:
    display_menu()
    choice = input("\nSelect an option: ")

    if choice == "1":
      display_all_pokemon(pokemon_list)
    elif choice == "2":
      search_pokemon(pokemon_list)
    elif choice == "3":
      display_statistics(pokemon_list)
    elif choice == "4":
      show_tallest_pokemon(pokemon_list)
    elif choice == "5":
      create_height_chart(pokemon_list)
    elif choice == "6":
      print("Goodbye!")
      break

if __name__ == "__main__":
  main()