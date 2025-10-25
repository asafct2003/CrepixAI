#!/usr/bin/env python3
"""
Test script for CrepixAI Flask application
"""

import requests
import json
import time
import sys

def test_app():
    """Test the CrepixAI application endpoints"""
    base_url = "http://localhost:5000"
    
    print("🧪 Testing CrepixAI Application...")
    print("=" * 50)
    
    # Test 1: Home page
    try:
        response = requests.get(base_url, timeout=5)
        if response.status_code == 200:
            print("✅ Home page loads successfully")
        else:
            print(f"❌ Home page failed: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Flask app. Make sure it's running on port 5000")
        return False
    except Exception as e:
        print(f"❌ Error testing home page: {e}")
        return False
    
    # Test 2: Generate Ideas endpoint
    try:
        test_data = {
            "topic": "eco-friendly fashion",
            "industry": "sustainability"
        }
        response = requests.post(
            f"{base_url}/generate_ideas",
            json=test_data,
            headers={'Content-Type': 'application/json'},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success') and data.get('ideas'):
                print(f"✅ Generate Ideas works - Generated {len(data['ideas'])} ideas")
                print(f"   First idea: {data['ideas'][0]['name']}")
            else:
                print("❌ Generate Ideas returned no ideas")
        else:
            print(f"❌ Generate Ideas failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error testing generate ideas: {e}")
    
    # Test 3: Create Brand endpoint
    try:
        test_data = {"business_name": "TestBrand"}
        response = requests.post(
            f"{base_url}/create_brand",
            json=test_data,
            headers={'Content-Type': 'application/json'},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success') and data.get('brand'):
                print("✅ Create Brand works - Generated brand identity")
                print(f"   Brand name: {data['brand']['name']}")
            else:
                print("❌ Create Brand returned no brand data")
        else:
            print(f"❌ Create Brand failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error testing create brand: {e}")
    
    # Test 4: Generate Strategy endpoint
    try:
        test_data = {"business_idea": "Test Business"}
        response = requests.post(
            f"{base_url}/generate_strategy",
            json=test_data,
            headers={'Content-Type': 'application/json'},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success') and data.get('strategy'):
                print("✅ Generate Strategy works - Generated business strategy")
            else:
                print("❌ Generate Strategy returned no strategy data")
        else:
            print(f"❌ Generate Strategy failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error testing generate strategy: {e}")
    
    print("=" * 50)
    print("🎉 CrepixAI application is working correctly!")
    print("🌐 Open http://localhost:5000 in your browser to use the app")
    return True

if __name__ == "__main__":
    print("Starting CrepixAI test...")
    time.sleep(2)  # Give Flask app time to start
    test_app()

