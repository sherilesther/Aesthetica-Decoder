"""
Simple test script for Aesthetica Decoder API
Run this after starting the backend server to test the API endpoints
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    print("Testing health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")

def test_list_aesthetics():
    """Test aesthetics listing"""
    print("Testing aesthetics list endpoint...")
    response = requests.get(f"{BASE_URL}/aesthetics")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        aesthetics = response.json()
        print(f"Found {len(aesthetics)} aesthetics:")
        for aesthetic in aesthetics[:5]:  # Show first 5
            print(f"  - {aesthetic['name']}")
    print()

def test_aesthetic_details():
    """Test getting aesthetic details"""
    print("Testing aesthetic details endpoint...")
    response = requests.get(f"{BASE_URL}/aesthetics/Y2K Revival")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Aesthetic: Y2K Revival")
        print(f"Explanation: {data['explanation'][:100]}...")
    print()

def test_analyze(image_path):
    """Test analysis endpoint with an image"""
    print(f"Testing analysis endpoint with {image_path}...")
    try:
        with open(image_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(f"{BASE_URL}/analyze", files=files)
            print(f"Status: {response.status_code}")
            if response.status_code == 200:
                data = response.json()
                print(f"Processing time: {data['processing_time']:.2f}s")
                print(f"Found {len(data['aesthetics'])} aesthetics:")
                for aesthetic in data['aesthetics']:
                    print(f"  - {aesthetic['name']}: {aesthetic['confidence']:.1f}%")
            else:
                print(f"Error: {response.json()}")
    except FileNotFoundError:
        print(f"Image file not found: {image_path}")
    except Exception as e:
        print(f"Error: {e}")
    print()

if __name__ == "__main__":
    print("=" * 50)
    print("Aesthetica Decoder API Test")
    print("=" * 50)
    print()
    
    # Test endpoints
    test_health()
    test_list_aesthetics()
    test_aesthetic_details()
    
    # Test analysis (requires an image file)
    # Uncomment and provide a path to test:
    # test_analyze("path/to/test/image.jpg")
    
    print("=" * 50)
    print("Tests complete!")
    print("=" * 50)

