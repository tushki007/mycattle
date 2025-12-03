"""
Test script for YOLOv8 Cattle Recognition System
==============================================

This script demonstrates how to test the YOLOv8-powered cattle recognition API.
"""

import requests
import json

def test_api_endpoints():
    """Test all API endpoints."""
    base_url = "http://localhost:5000"
    
    print("🐄 Testing YOLOv8 Cattle Recognition System")
    print("=" * 50)
    
    # Test 1: Health check
    print("\n1. Testing health endpoint...")
    try:
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            print("✅ Health check passed")
            health_data = response.json()
            print(f"   Service: {health_data['service']}")
            print(f"   Version: {health_data['version']}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Health check error: {str(e)}")
    
    # Test 2: Model info
    print("\n2. Testing YOLOv8 model info...")
    try:
        response = requests.get(f"{base_url}/api/model-info")
        if response.status_code == 200:
            print("✅ Model info retrieved successfully")
            model_data = response.json()
            if 'model_info' in model_data:
                info = model_data['model_info']
                print(f"   Model Status: {info.get('status', 'Unknown')}")
                print(f"   Model Type: {info.get('model_type', 'Unknown')}")
                print(f"   Device: {info.get('device', 'Unknown')}")
                print(f"   Confidence Threshold: {info.get('confidence_threshold', 'Unknown')}")
                print(f"   Supported Classes: {info.get('supported_classes', [])}")
            
            if 'capabilities' in model_data:
                caps = model_data['capabilities']
                print("\n   🚀 YOLOv8 Capabilities:")
                for capability, status in caps.items():
                    emoji = "✅" if status else "❌"
                    print(f"      {emoji} {capability.replace('_', ' ').title()}: {status}")
        else:
            print(f"❌ Model info failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Model info error: {str(e)}")
    
    # Test 3: System stats
    print("\n3. Testing system statistics...")
    try:
        response = requests.get(f"{base_url}/api/stats")
        if response.status_code == 200:
            print("✅ System stats retrieved successfully")
            stats_data = response.json()
            if 'stats' in stats_data:
                stats = stats_data['stats']
                print(f"   Total Breeds Supported: {stats.get('total_breeds_supported', 0)}")
                print(f"   Animal Types: {stats.get('supported_animal_types', [])}")
                print(f"   API Version: {stats.get('api_version', 'Unknown')}")
                
                if 'recognition_methods' in stats:
                    methods = stats['recognition_methods']
                    print(f"\n   🔬 Recognition Methods:")
                    print(f"      Primary: {methods.get('primary', 'Unknown')}")
                    print(f"      Fallback 1: {methods.get('fallback_1', 'Unknown')}")
                    print(f"      Fallback 2: {methods.get('fallback_2', 'Unknown')}")
                
                if 'yolo_model_info' in stats:
                    yolo_info = stats['yolo_model_info']
                    print(f"\n   🤖 YOLO Model Status: {yolo_info.get('status', 'Unknown')}")
        else:
            print(f"❌ System stats failed: {response.status_code}")
    except Exception as e:
        print(f"❌ System stats error: {str(e)}")
    
    # Test 4: Supported animals
    print("\n4. Testing supported animals...")
    try:
        response = requests.get(f"{base_url}/api/supported-animals")
        if response.status_code == 200:
            print("✅ Supported animals retrieved successfully")
            animals_data = response.json()
            if 'data' in animals_data:
                data = animals_data['data']
                print(f"   Total Breeds: {animals_data.get('total_breeds', 0)}")
                for animal_type, breeds in data.items():
                    print(f"   📋 {animal_type.title()}: {len(breeds)} breeds")
                    # Show first few breeds as examples
                    breed_names = list(breeds.keys())[:3]
                    if breed_names:
                        print(f"      Examples: {', '.join(breed_names)}")
        else:
            print(f"❌ Supported animals failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Supported animals error: {str(e)}")
    
    print(f"\n🎯 API Testing Complete!")
    print(f"\nℹ️  Next Steps:")
    print(f"   1. Upload an image of cattle/livestock to test YOLOv8 recognition")
    print(f"   2. Use the /api/analyze endpoint for image analysis")
    print(f"   3. YOLOv8 will detect animals and classify breeds automatically")
    print(f"   4. The system provides fallback methods if YOLOv8 fails")
    print(f"\n📡 Server running at: {base_url}")

if __name__ == "__main__":
    test_api_endpoints()