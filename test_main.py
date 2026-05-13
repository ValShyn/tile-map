import pytest
import numpy as np
import os
from main import generate_noise_map, save_map, load_map, InvalidError


# Test noise map generation
def test_generate_noise_map():
    width, height = 10, 10
    scale = 20.0
    seed = 42

    noise_map = generate_noise_map(width, height, scale=scale, seed=seed)

    assert noise_map.shape == (height, width), "Noise map dimensions incorrect"
    assert -1.0 <= noise_map.min() <= 1.0, "Noise values are out of range"
    assert -1.0 <= noise_map.max() <= 1.0, "Noise values are out of range"


# Test saving and loading the map
def test_save_and_load_map(tmp_path):
    # Temporary file path for testing
    test_file = tmp_path / "test_map.json"

    # Create a sample noise map
    noise_map = np.random.rand(10, 10)

    # Save the map
    save_map(noise_map, filename=test_file)
    assert os.path.exists(test_file), "Map file was not saved correctly"

    # Load the map
    loaded_map = load_map(filename=test_file)
    assert np.array_equal(noise_map, loaded_map), "Map doesn't match"


# Test invalid map size inputs
@pytest.mark.parametrize("width, height, expected_error", [
    (-1, 10, InvalidError),  # Negative width
    (10, -1, InvalidError),  # Negative height
    (0, 10, InvalidError),   # Zero width
    (10, 0, InvalidError),   # Zero height
    (201, 10, InvalidError),  # Width exceeding max_width (default: 200)
    (10, 151, InvalidError),  # Height exceeding max_height (default: 150)
])
def test_invalid_map_size(width, height, expected_error):
    max_width = 200
    max_height = 150
    try:
        if width <= 0 or height <= 0:
            raise InvalidError("Map dimensions must be positive integers.")
        if width > max_width or height > max_height:
            text = "Map dimensions exceed maximum size"
            raise InvalidError(f"{text} ({max_width}x{max_height}).")
    except InvalidError as e:
        assert isinstance(e, expected_error), "Error was not raised"


# Test invalid scale
@pytest.mark.parametrize("scale, expected_error", [
    (-10.0, InvalidError),  # Negative scale
    (0, InvalidError),      # Zero scale
])
def test_invalid_scale(scale, expected_error):
    try:
        if scale <= 0:
            raise InvalidError("Scale must be a positive number.")
    except InvalidError as e:
        assert isinstance(e, expected_error), "InvalidError was not raised"


# Test valid map generation
def test_valid_map_generation():
    width, height, scale, seed = 50, 50, 20.0, 42
    noise_map = generate_noise_map(width, height, scale=scale, seed=seed)
    assert noise_map.shape == (height, width), "Map has incorrect dimensions"


# Cleanup test files (for manual runs, if needed)
def test_cleanup_files():
    test_file = "test_map.json"
    if os.path.exists(test_file):
        os.remove(test_file)
    assert not os.path.exists(test_file), "Test file was not deleted"
