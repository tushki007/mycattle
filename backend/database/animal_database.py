"""
Comprehensive Animal Database
============================

This module contains detailed information about domestic animals including:
- Cattle breeds
- Buffalo breeds  
- Goat breeds
- Sheep breeds
- Other livestock

Each breed includes:
- Physical characteristics
- Origin and history
- Production capabilities
- Temperament and behavior
- Adaptability information
"""

class AnimalDatabase:
    """Comprehensive database of domestic animal breeds and their characteristics."""
    
    def __init__(self):
        self.animal_data = {
            'cattle': {
                'Gir': {
                    'breed_name': 'Gir',
                    'origin': 'Gujarat, India',
                    'category': 'Dairy',
                    'weight_range': {'male': '540-650 kg', 'female': '385-465 kg'},
                    'height_range': {'male': '135-145 cm', 'female': '125-135 cm'},
                    'milk_yield': '1200-1800 kg per lactation',
                    'lactation_period': '270-300 days',
                    'colors': ['White with red/brown patches', 'Predominantly white'],
                    'physical_traits': [
                        'Distinctive bulging forehead',
                        'Long pendulous ears',
                        'Dewlap well developed',
                        'Medium sized hump in males',
                        'Compact body structure'
                    ],
                    'temperament': 'Docile and calm',
                    'heat_tolerance': 'Excellent',
                    'disease_resistance': 'High',
                    'adaptability': 'Excellent for hot climate',
                    'special_features': [
                        'Good mothering ability',
                        'Hardy breed',
                        'Tick resistant',
                        'Known for longevity'
                    ],
                    'description': 'One of the best indigenous dairy breeds of India, known for heat tolerance and disease resistance.',
                    'emoji': '🐄'
                },
                
                'Sahiwal': {
                    'breed_name': 'Sahiwal',
                    'origin': 'Punjab, Pakistan/India',
                    'category': 'Dairy',
                    'weight_range': {'male': '450-500 kg', 'female': '350-400 kg'},
                    'height_range': {'male': '140-150 cm', 'female': '130-140 cm'},
                    'milk_yield': '2270 kg per lactation',
                    'lactation_period': '300-320 days',
                    'colors': ['Light brown', 'Dark brown', 'Reddish dun'],
                    'physical_traits': [
                        'Loose skin with folds',
                        'Medium sized hump',
                        'Well-developed udder',
                        'Drooping ears',
                        'Strong legs'
                    ],
                    'temperament': 'Docile and gentle',
                    'heat_tolerance': 'Excellent',
                    'disease_resistance': 'High',
                    'adaptability': 'Very good for tropical climate',
                    'special_features': [
                        'High milk yield',
                        'Good feed conversion efficiency',
                        'Long lactation period',
                        'Good fertility'
                    ],
                    'description': 'Excellent dairy breed known for high milk production and adaptability to hot climate.',
                    'emoji': '🐄'
                },
                
                'Red Sindhi': {
                    'breed_name': 'Red Sindhi',
                    'origin': 'Sindh Province (now Pakistan)',
                    'category': 'Dairy',
                    'weight_range': {'male': '400-450 kg', 'female': '270-320 kg'},
                    'height_range': {'male': '130-140 cm', 'female': '115-125 cm'},
                    'milk_yield': '1590 kg per lactation',
                    'lactation_period': '280-300 days',
                    'colors': ['Dark red', 'Light red', 'Red with white markings'],
                    'physical_traits': [
                        'Compact body structure',
                        'Well-developed udder',
                        'Strong legs and hooves',
                        'Medium sized ears',
                        'Small hump'
                    ],
                    'temperament': 'Active but manageable',
                    'heat_tolerance': 'Excellent',
                    'disease_resistance': 'High, especially tick resistant',
                    'adaptability': 'Excellent for arid regions',
                    'special_features': [
                        'Excellent heat resistance',
                        'Tick and parasite resistant',
                        'Hardy breed',
                        'Good grazing ability'
                    ],
                    'description': 'Hardy dairy breed well adapted to hot climate and arid conditions.',
                    'emoji': '🐄'
                },
                
                'Holstein Friesian': {
                    'breed_name': 'Holstein Friesian',
                    'origin': 'Netherlands and Northern Germany',
                    'category': 'Dairy',
                    'weight_range': {'male': '900-1000 kg', 'female': '580-650 kg'},
                    'height_range': {'male': '150-160 cm', 'female': '145-155 cm'},
                    'milk_yield': '6000-8000 kg per lactation',
                    'lactation_period': '305-365 days',
                    'colors': ['Black and white', 'Red and white'],
                    'physical_traits': [
                        'Large body frame',
                        'Distinctive color pattern',
                        'Large udder capacity',
                        'Tall stature',
                        'Strong skeletal frame'
                    ],
                    'temperament': 'Generally calm but can be aggressive',
                    'heat_tolerance': 'Poor',
                    'disease_resistance': 'Moderate',
                    'adaptability': 'Best suited for temperate climate',
                    'special_features': [
                        'Highest milk producing breed',
                        'Excellent feed conversion',
                        'Large body size',
                        'Good genetic merit'
                    ],
                    'description': 'World\'s highest milk producing dairy breed, requires good management and temperate climate.',
                    'emoji': '🐄'
                },
                
                'Jersey': {
                    'breed_name': 'Jersey',
                    'origin': 'Jersey Island, UK',
                    'category': 'Dairy',
                    'weight_range': {'male': '540-680 kg', 'female': '360-450 kg'},
                    'height_range': {'male': '125-135 cm', 'female': '115-125 cm'},
                    'milk_yield': '4000-5000 kg per lactation',
                    'lactation_period': '300-320 days',
                    'colors': ['Light brown', 'Fawn', 'Dark brown'],
                    'physical_traits': [
                        'Small to medium body size',
                        'Dished face profile',
                        'Large prominent eyes',
                        'Sharp withers',
                        'Well-attached udder'
                    ],
                    'temperament': 'Alert and nervous',
                    'heat_tolerance': 'Good',
                    'disease_resistance': 'Moderate',
                    'adaptability': 'Good for subtropical regions',
                    'special_features': [
                        'Highest butterfat content in milk',
                        'Efficient feed conversion',
                        'Small body size advantage',
                        'Early maturity'
                    ],
                    'description': 'Small but efficient dairy breed producing high-quality milk with excellent butterfat content.',
                    'emoji': '🐄'
                }
            },
            
            'buffalo': {
                'Murrah': {
                    'breed_name': 'Murrah',
                    'origin': 'Haryana, India',
                    'category': 'Dairy',
                    'weight_range': {'male': '550-650 kg', 'female': '450-550 kg'},
                    'height_range': {'male': '140-150 cm', 'female': '130-140 cm'},
                    'milk_yield': '1500-2000 kg per lactation',
                    'lactation_period': '280-300 days',
                    'colors': ['Jet black'],
                    'physical_traits': [
                        'Coiled horns curving backward',
                        'Black skin and hair',
                        'Well-developed udder',
                        'Strong muscular body',
                        'Prominent forehead'
                    ],
                    'temperament': 'Docile and calm',
                    'heat_tolerance': 'Excellent',
                    'disease_resistance': 'High',
                    'adaptability': 'Excellent for hot humid climate',
                    'special_features': [
                        'Premier dairy buffalo breed',
                        'High milk fat content',
                        'Good mothering ability',
                        'Long productive life'
                    ],
                    'description': 'Premier dairy buffalo breed of India, known for high milk yield and excellent adaptability.',
                    'emoji': '🐃'
                },
                
                'Nili-Ravi': {
                    'breed_name': 'Nili-Ravi',
                    'origin': 'Punjab, Pakistan/India',
                    'category': 'Dairy',
                    'weight_range': {'male': '650-750 kg', 'female': '500-650 kg'},
                    'height_range': {'male': '145-155 cm', 'female': '135-145 cm'},
                    'milk_yield': '2000-2500 kg per lactation',
                    'lactation_period': '300-320 days',
                    'colors': ['Black with white markings on face and legs'],
                    'physical_traits': [
                        'White markings on face',
                        'White socks on legs',
                        'Large body frame',
                        'Curved horns',
                        'Prominent udder'
                    ],
                    'temperament': 'Generally docile',
                    'heat_tolerance': 'Excellent',
                    'disease_resistance': 'High',
                    'adaptability': 'Very good for hot climate',
                    'special_features': [
                        'Highest milk producing buffalo breed',
                        'Large body size',
                        'Good fertility',
                        'Hardy breed'
                    ],
                    'description': 'Highest milk producing buffalo breed in the world, excellent for commercial dairy farming.',
                    'emoji': '🐃'
                },
                
                'Surti': {
                    'breed_name': 'Surti',
                    'origin': 'Gujarat, India',
                    'category': 'Dairy',
                    'weight_range': {'male': '450-500 kg', 'female': '350-400 kg'},
                    'height_range': {'male': '130-140 cm', 'female': '120-130 cm'},
                    'milk_yield': '1200-1500 kg per lactation',
                    'lactation_period': '270-290 days',
                    'colors': ['Black', 'Brown'],
                    'physical_traits': [
                        'Medium body size',
                        'Sickle-shaped horns',
                        'Well-developed udder',
                        'Compact body structure',
                        'Strong legs'
                    ],
                    'temperament': 'Docile and manageable',
                    'heat_tolerance': 'Excellent',
                    'disease_resistance': 'High',
                    'adaptability': 'Good for coastal regions',
                    'special_features': [
                        'High butterfat content',
                        'Compact size advantage',
                        'Disease resistant',
                        'Good for small farms'
                    ],
                    'description': 'Compact dairy buffalo breed with high-quality milk, suitable for small-scale farming.',
                    'emoji': '🐃'
                }
            },
            
            'goat': {
                'Jamunapari': {
                    'breed_name': 'Jamunapari',
                    'origin': 'Uttar Pradesh, India',
                    'category': 'Dual Purpose (Milk and Meat)',
                    'weight_range': {'male': '65-90 kg', 'female': '40-60 kg'},
                    'height_range': {'male': '90-100 cm', 'female': '75-85 cm'},
                    'milk_yield': '2-3 liters per day',
                    'lactation_period': '200-250 days',
                    'colors': ['White', 'Light brown', 'Mixed colors'],
                    'physical_traits': [
                        'Large body size',
                        'Long drooping ears',
                        'Roman nose',
                        'Long legs',
                        'Short tail'
                    ],
                    'temperament': 'Active and alert',
                    'heat_tolerance': 'Good',
                    'disease_resistance': 'Moderate',
                    'adaptability': 'Good for semi-arid regions',
                    'special_features': [
                        'Largest goat breed in India',
                        'Good milk production',
                        'Fast growth rate',
                        'Hardy breed'
                    ],
                    'description': 'Largest indigenous goat breed of India, excellent for both milk and meat production.',
                    'emoji': '🐐'
                },
                
                'Boer': {
                    'breed_name': 'Boer',
                    'origin': 'South Africa',
                    'category': 'Meat',
                    'weight_range': {'male': '110-135 kg', 'female': '90-100 kg'},
                    'height_range': {'male': '75-85 cm', 'female': '65-75 cm'},
                    'milk_yield': 'Limited (mainly for kids)',
                    'lactation_period': '150-180 days',
                    'colors': ['White body with brown/red head'],
                    'physical_traits': [
                        'Muscular body build',
                        'Brown/red head',
                        'White body',
                        'Pendulous ears',
                        'Fast growth rate'
                    ],
                    'temperament': 'Calm and docile',
                    'heat_tolerance': 'Good',
                    'disease_resistance': 'High',
                    'adaptability': 'Excellent for various climates',
                    'special_features': [
                        'Excellent meat quality',
                        'Fast weight gain',
                        'Good feed conversion',
                        'High fertility'
                    ],
                    'description': 'Premier meat goat breed known for excellent meat quality and fast growth rate.',
                    'emoji': '🐐'
                }
            },
            
            'sheep': {
                'Deccani': {
                    'breed_name': 'Deccani',
                    'origin': 'Maharashtra, India',
                    'category': 'Meat and Wool',
                    'weight_range': {'male': '40-45 kg', 'female': '25-30 kg'},
                    'height_range': {'male': '65-70 cm', 'female': '55-60 cm'},
                    'wool_yield': '1-1.5 kg per year',
                    'colors': ['Black', 'Brown', 'White', 'Mixed'],
                    'physical_traits': [
                        'Medium body size',
                        'Coarse wool',
                        'Strong constitution',
                        'Adapted to dry climate',
                        'Hardy appearance'
                    ],
                    'temperament': 'Hardy and active',
                    'heat_tolerance': 'Excellent',
                    'disease_resistance': 'High',
                    'adaptability': 'Excellent for dry regions',
                    'special_features': [
                        'Drought resistant',
                        'Good meat quality',
                        'Hardy breed',
                        'Low maintenance'
                    ],
                    'description': 'Hardy indigenous sheep breed well adapted to dry and semi-arid conditions.',
                    'emoji': '🐑'
                }
            }
        }
    
    def get_all_animals(self):
        """Get all animals with basic information."""
        animals = []
        for animal_type, breeds in self.animal_data.items():
            for breed_name, breed_info in breeds.items():
                animals.append({
                    'animal_type': animal_type,
                    'breed_name': breed_name,
                    'origin': breed_info['origin'],
                    'category': breed_info['category'],
                    'emoji': breed_info.get('emoji', '🐄')
                })
        return animals
    
    def get_breed_info(self, animal_type, breed_name):
        """Get detailed information about a specific breed."""
        if animal_type in self.animal_data:
            return self.animal_data[animal_type].get(breed_name)
        return None
    
    def get_animal_types(self):
        """Get list of supported animal types."""
        return list(self.animal_data.keys())
    
    def get_breeds_by_type(self, animal_type):
        """Get all breeds for a specific animal type."""
        if animal_type in self.animal_data:
            return list(self.animal_data[animal_type].keys())
        return []
    
    def search_breeds(self, query):
        """Search for breeds by name or characteristics."""
        results = []
        query_lower = query.lower()
        
        for animal_type, breeds in self.animal_data.items():
            for breed_name, breed_info in breeds.items():
                # Search in breed name
                if query_lower in breed_name.lower():
                    results.append({
                        'animal_type': animal_type,
                        'breed_name': breed_name,
                        'match_type': 'name',
                        'breed_info': breed_info
                    })
                # Search in origin
                elif query_lower in breed_info['origin'].lower():
                    results.append({
                        'animal_type': animal_type,
                        'breed_name': breed_name,
                        'match_type': 'origin',
                        'breed_info': breed_info
                    })
                # Search in description
                elif query_lower in breed_info['description'].lower():
                    results.append({
                        'animal_type': animal_type,
                        'breed_name': breed_name,
                        'match_type': 'description',
                        'breed_info': breed_info
                    })
        
        return results