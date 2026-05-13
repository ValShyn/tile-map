# Procedural Tile Map Generator

**Interactive procedural map generator using Perlin noise**

This project allows you to generate 2D tile-based maps with adjustable parameters like size, scale, and seed. The maps are visualized with distinct terrains such as water, land, mountains, and snow. You can save and load maps to/from files, and error handling is in place for invalid inputs.

---

## 📂 Project Structure
```
Tile Map
├── main.py              # Main application script
├── test_main.py         # Unit tests using pytest
├── examples             # examples of tile maps
│   ├──example1.png     
│   ├──example2.png    
│   ├──example3.png         
├── requirements.txt     # List of dependencies for the project
└── README.md     
```
---

### Files Description

- **`main.py`**:
    - Contains the core functionality for generating and displaying procedural maps using Perlin noise. The user can input parameters like map dimensions, noise scale, and seed for map generation.
    - The file also includes functionality to save and load maps from a `.json` file.

- **`test_main.py`**:
    - Contains unit tests using **pytest** to ensure the correctness of the map generation logic, error handling for invalid inputs, and the correct functioning of the save/load functionality.

- **`examples`**:
    - Examples of tile maps.

- **`README.md`**:
    - Provides a description of the project, instructions for usage, and details about the project structure and how to run the application.

- **`requirements.txt`**:
    - A file that lists all necessary dependencies for the project. It ensures that the required libraries and versions are installed using `pip`.

## 🛠️ Features

- **Procedural Generation**: Use Perlin noise to create unique 2D maps.
- **Customizable Settings**:
  - **Map Size**: Set the width and height of the map.
  - **Noise Scale**: Adjust the granularity of the noise (float value).
  - **Seed**: Set a seed for deterministic map generation.
- **Save & Load Maps**: Save the generated map to a `.json` file and load it later.
- **Visual Representation**: Different terrain types are represented with colors:
  - Blue: Water
  - Green: Land
  - Gray: Mountains
  - White: Snow
- **Error Handling**: Provides error messages for invalid inputs like negative dimensions or invalid scale.

---

## 🚀 Getting Started

### Prerequisites

To run this project, ensure you have **Python 3.8** or higher installed.

### Installing Dependencies

Before running the application, you need to install the required dependencies.

1. Clone the repository:

    ```bash
    git clone https://gitlab.com/your-repository/procedural-tile-map-generator.git
    cd procedural-tile-map-generator
    ```

2. Install the required dependencies using **`requirements.txt`**:

    ```bash
    pip install -r requirements.txt
    ```

This will automatically install the following libraries:

- `pygame`
- `numpy`
- `noise`
- `pytest`

---

### Running the Application

1. To run the application, execute the following command:

    ```bash
    python3 main.py
    ```

2. **Interactive Inputs**:
    - **Width and Height**: Define the map's dimensions (must be positive integers and within the allowed maximum values).
    - **Scale**: Adjust the noise scale (positive float).
    - **Seed**: Set a seed for reproducible noise generation.

3. **In-App Controls**:
    - **S**: Save the current map to `map.json`.
    - **L**: Load a previously saved map from `map.json`.
    - **A**: Save the current map to `screenshot.png`.
    - **Q**: Quit the application.

---

## ⚠️ Error Handling

The program will handle and raise errors in the following cases:

- **Invalid Dimensions**: If the width or height is zero or negative, or exceeds the maximum allowed dimensions (default: 200x150).
- **Invalid Scale**: If the scale is zero or negative.
- **File Handling Errors**: If the file is missing or cannot be loaded.

---

## 🧪 Testing

This project uses **pytest** to ensure the correctness of the functionality.

### Running Tests

To run the unit tests:

1. Install **pytest** (if not already installed):

    ```bash
    pip3 install pytest
    ```

2. Run the tests with:

    ```bash
    pytest test_main.py
    ```

This will execute all test cases defined in `test_main.py`.

---

## 📈 Example Output

![Tile Map](examples/example1.png)
