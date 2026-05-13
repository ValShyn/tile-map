import pygame
import numpy as np
from noise import pnoise2
import json
import os


class InvalidError(Exception):
    pass


# Constants (initial window size)
TILE_SIZE = 20


# Function to generate the noise map
def generate_noise_map(width: int, height, scale=10.0, octaves=6,
                       persistence=0.5, lacunarity=2.0, seed=0):
    noise_map = np.zeros((height, width))
    for y in range(height):
        for x in range(width):
            noise_value = pnoise2(x / scale,
                                  y / scale,
                                  octaves=octaves,
                                  persistence=persistence,
                                  lacunarity=lacunarity,
                                  repeatx=width,
                                  repeaty=height,
                                  base=seed)
            noise_map[y][x] = noise_value
    return noise_map


def save_screen_as_image(screen, filename="screenshot.png"):
    pygame.image.save(screen, filename)
    print(f"Screenshot saved as {filename}")


# Function to draw the map
def draw_map(screen, noise_map, tile_size):
    colors = {"water": (0, 0, 255),
              "land": (34, 139, 34),
              "mountain": (80, 80, 80),
              "snow": (255, 255, 255)}
    border_color = (0, 0, 0)  # Black border

    for y in range(noise_map.shape[0]):
        for x in range(noise_map.shape[1]):
            value = noise_map[y][x]
            color = colors["land"]
            if value < -0.05:
                color = colors["water"]
            elif value > 0.1 and value < 0.2:
                color = colors["mountain"]
            elif value >= 0.2:
                color = colors["snow"]

            rect = pygame.Rect(x * tile_size,
                               y * tile_size,
                               tile_size,
                               tile_size)
            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, border_color, rect, 1)  # Draw the border


# Function to save the map to a file
def save_map(noise_map, filename="map.json"):
    map_data = noise_map.tolist()  # Convert numpy array to list for saving
    with open(filename, 'w') as f:
        json.dump(map_data, f)
    print(f"Map saved as {filename}")


# Function to load the map from a file
def load_map(filename="map.json"):
    if not os.path.exists(filename):
        print(f"{filename} does not exist.")
        return None

    with open(filename, 'r') as f:
        map_data = json.load(f)
    return np.array(map_data)


# Main function
def main():
    pygame.init()

    # Ensure that the map size fits in the window size
    max_width = 200  # Max width of the map, can adjust based on needs
    max_height = 150  # Max height of the map, can adjust based on needs

    while True:
        try:
            map_width = int(input('Enter the width of the map (+int): '))
            map_height = int(input('Enter the height of the map (+int): '))

            # Validate that the dimensions are positive
            if map_width <= 0 or map_height <= 0:
                raise InvalidError("Map dimensions must be positive integers.")
            if map_width > max_width or map_height > max_height:
                raise InvalidError(f"Maximum size is {max_width}x{max_height}")

            break  # Exit loop if inputs are valid
        except ValueError:
            print("Invalid input. Please enter integers only.")
        except InvalidError as e:
            print(e)

    while True:
        try:
            scale = float(input('Enter the scale for noise generation: '))
            if scale <= 0:
                raise InvalidError("Scale must be a positive number.")
            break
        except ValueError:
            print("Invalid input. Please enter a float (e.g., 20.0).")
        except InvalidError as e:
            print(e)

    # User input for seed
    while True:
        try:
            seed = int(input('Enter the seed for noise generation (int): '))
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")

    # Generate the noise maps
    noise_map = generate_noise_map(map_width,
                                   map_height,
                                   scale=scale,
                                   seed=seed)
    noise_map2 = generate_noise_map(map_width,
                                    map_height,
                                    scale=scale * 2,
                                    seed=seed + 1)  # Example of varying seed

    map_width = min(map_width, max_width)
    map_height = min(map_height, max_height)

    # Resize the window to fit the map
    window_width = map_width * TILE_SIZE
    window_height = map_height * TILE_SIZE
    screen = pygame.display.set_mode((window_width, window_height))

    pygame.display.set_caption("Tile Map")

    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                # Saving the map
                if event.key == pygame.K_a:
                    save_screen_as_image(screen)  # Save screen image
                if event.key == pygame.K_s:
                    save_map(noise_map)
                # Loading the map
                elif event.key == pygame.K_l:
                    loaded_map = load_map()
                    if loaded_map is not None:
                        noise_map = loaded_map
                # Exit the program
                elif event.key == pygame.K_q:
                    running = False

        screen.fill((0, 0, 0))  # Clear the screen
        draw_map(screen, noise_map2, TILE_SIZE)
        pygame.display.flip()  # Update the screen
        clock.tick(30)  # Limit the frame rate to 30 FPS

    pygame.quit()


if __name__ == "__main__":
    main()
