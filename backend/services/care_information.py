"""
Care Information Service
========================

This service provides comprehensive care information for domestic animals including:
- Feeding plans and diet recommendations
- Shelter and housing requirements
- Health maintenance and disease prevention
- Breeding and reproduction guidance
- General care tips and best practices
"""

from datetime import datetime
from typing import Dict, List, Any

class CareInformationService:
    """Service for providing comprehensive animal care information."""
    
    def __init__(self, animal_database):
        self.animal_db = animal_database
        self.care_data = self._initialize_care_data()
    
    def _initialize_care_data(self):
        """Initialize comprehensive care information for all animal types."""
        return {
            'cattle': {
                'feeding': {
                    'daily_requirements': {
                        'dry_matter': '3-4% of body weight',
                        'crude_protein': '12-14% of dry matter',
                        'energy': '65-70% TDN',
                        'water': '30-50 liters per day'
                    },
                    'feed_types': {
                        'roughage': [
                            'Green fodder (berseem, lucerne, oat)',
                            'Dry fodder (wheat straw, rice straw)',
                            'Silage (maize, sorghum)',
                            'Hay (good quality grass hay)'
                        ],
                        'concentrate': [
                            'Wheat bran',
                            'Rice bran',
                            'Cotton seed cake',
                            'Groundnut cake',
                            'Maize grain',
                            'Barley grain'
                        ],
                        'minerals': [
                            'Common salt',
                            'Mineral mixture',
                            'Calcium supplements',
                            'Phosphorus supplements'
                        ]
                    },
                    'feeding_schedule': {
                        'morning': '6:00-8:00 AM - Green fodder + concentrate',
                        'noon': '12:00-1:00 PM - Dry fodder',
                        'evening': '5:00-7:00 PM - Green fodder + concentrate',
                        'night': '9:00 PM - Dry fodder'
                    },
                    'special_requirements': {
                        'pregnant_cows': [
                            'Increase concentrate by 1-2 kg during last 2 months',
                            'Provide calcium-rich feed',
                            'Ensure adequate protein supply',
                            'Avoid feeding moldy or spoiled feed'
                        ],
                        'lactating_cows': [
                            'Increase feed quantity by 50%',
                            'Provide high-quality protein',
                            'Ensure fresh water availability',
                            'Feed little and often'
                        ],
                        'calves': [
                            'Colostrum within 4-6 hours of birth',
                            'Milk feeding for first 8-10 weeks',
                            'Introduce concentrates at 2-3 weeks',
                            'Gradual weaning at 8-12 weeks'
                        ]
                    }
                },
                'shelter': {
                    'housing_types': [
                        'Open loose housing system',
                        'Covered loose housing',
                        'Conventional barn',
                        'Free stall barn'
                    ],
                    'space_requirements': {
                        'covered_area': '3.5-4.0 sq.m per animal',
                        'open_area': '8-10 sq.m per animal',
                        'feeding_space': '60-75 cm per animal',
                        'height': 'Minimum 3-4 meters'
                    },
                    'design_features': {
                        'ventilation': [
                            'Cross ventilation for air circulation',
                            'Ridge ventilation for hot air escape',
                            'Windows/openings: 15-20% of floor area'
                        ],
                        'flooring': [
                            'Concrete flooring with rough finish',
                            'Proper slope for drainage (1:100)',
                            'Rubber mats in resting areas',
                            'Non-slip surface'
                        ],
                        'drainage': [
                            'Proper drainage system',
                            'Avoid water logging',
                            'Separate drainage for urine and rainwater'
                        ]
                    },
                    'environmental_control': {
                        'temperature': '18-24°C optimal',
                        'humidity': '60-70% relative humidity',
                        'lighting': 'Natural light preferred, 16-18 hours daily',
                        'protection': 'Protection from rain, wind, direct sunlight'
                    }
                },
                'health': {
                    'vaccination_schedule': {
                        'foot_and_mouth': 'Every 6 months',
                        'hemorrhagic_septicemia': 'Annual',
                        'black_quarter': 'Annual (for young animals)',
                        'brucellosis': 'Heifer calves at 4-8 months',
                        'anthrax': 'Annual in endemic areas'
                    },
                    'deworming': {
                        'frequency': 'Every 3-4 months',
                        'medicines': [
                            'Albendazole',
                            'Fenbendazole',
                            'Ivermectin',
                            'Levamisole'
                        ],
                        'dosage': 'As per veterinarian advice'
                    },
                    'common_diseases': {
                        'mastitis': {
                            'symptoms': ['Swollen udder', 'Hot and painful udder', 'Abnormal milk'],
                            'prevention': ['Proper milking hygiene', 'Clean environment', 'Regular udder washing'],
                            'treatment': 'Antibiotic therapy under veterinary guidance'
                        },
                        'diarrhea': {
                            'symptoms': ['Loose stools', 'Dehydration', 'Loss of appetite'],
                            'prevention': ['Clean water', 'Proper hygiene', 'Avoid sudden feed changes'],
                            'treatment': 'Fluid therapy and antibiotics if needed'
                        },
                        'respiratory_problems': {
                            'symptoms': ['Coughing', 'Nasal discharge', 'Difficulty breathing'],
                            'prevention': ['Good ventilation', 'Avoid overcrowding', 'Vaccination'],
                            'treatment': 'Veterinary consultation required'
                        }
                    },
                    'health_monitoring': [
                        'Daily observation of behavior',
                        'Check body temperature (normal: 38.5-39.5°C)',
                        'Monitor feed intake and milk production',
                        'Regular body condition scoring',
                        'Hoof trimming every 6 months'
                    ]
                },
                'breeding': {
                    'reproductive_cycle': {
                        'age_at_first_breeding': '15-18 months',
                        'estrus_cycle': '18-24 days',
                        'estrus_duration': '12-18 hours',
                        'gestation_period': '280-285 days',
                        'postpartum_breeding': '60-90 days after calving'
                    },
                    'breeding_methods': [
                        'Artificial Insemination (AI)',
                        'Natural service',
                        'Embryo transfer'
                    ],
                    'pregnancy_care': [
                        'Proper nutrition throughout pregnancy',
                        'Regular veterinary check-ups',
                        'Avoid stress and excessive movement',
                        'Dry period of 60 days before calving',
                        'Prepare calving pen 2 weeks before due date'
                    ]
                }
            },
            
            'buffalo': {
                'feeding': {
                    'daily_requirements': {
                        'dry_matter': '2.5-3.5% of body weight',
                        'crude_protein': '14-16% of dry matter',
                        'energy': '65-75% TDN',
                        'water': '40-60 liters per day'
                    },
                    'feed_types': {
                        'roughage': [
                            'Green fodder (berseem, maize, sorghum)',
                            'Dry fodder (paddy straw, wheat straw)',
                            'Aquatic plants (water hyacinth)',
                            'Tree leaves (banyan, pipal)'
                        ],
                        'concentrate': [
                            'Rice bran',
                            'Wheat bran',
                            'Mustard cake',
                            'Coconut cake',
                            'Maize grain'
                        ],
                        'supplements': [
                            'Urea molasses blocks',
                            'Mineral mixture',
                            'Salt licks',
                            'Bypass protein supplements'
                        ]
                    },
                    'special_feeding': {
                        'wallowing': 'Essential for digestion and comfort',
                        'feeding_time': 'Early morning and evening preferred',
                        'water_feeding': 'Buffalo can utilize aquatic plants effectively'
                    }
                },
                'shelter': {
                    'housing_requirements': {
                        'space': '4-5 sq.m covered area per animal',
                        'height': 'Minimum 4 meters for ventilation',
                        'wallowing_facility': 'Essential - pond or artificial tank'
                    },
                    'special_features': [
                        'Mud wallowing area',
                        'Shade during hot weather',
                        'Protection from cold winds',
                        'Easy access to water bodies'
                    ]
                },
                'health': {
                    'specific_care': [
                        'Regular wallowing for thermoregulation',
                        'Protection from heat stress',
                        'Prevention of skin diseases',
                        'Regular deworming'
                    ],
                    'common_issues': [
                        'Heat stress',
                        'Skin diseases',
                        'Foot rot',
                        'Mastitis'
                    ]
                }
            },
            
            'goat': {
                'feeding': {
                    'daily_requirements': {
                        'dry_matter': '3-5% of body weight',
                        'crude_protein': '12-18% depending on production stage',
                        'water': '3-5 liters per day',
                        'grazing': '6-8 hours daily preferred'
                    },
                    'feed_types': {
                        'browse': [
                            'Tree leaves (neem, banyan, babul)',
                            'Shrubs and bushes',
                            'Kitchen waste (vegetables)',
                            'Weeds and wild plants'
                        ],
                        'concentrates': [
                            'Crushed maize',
                            'Gram',
                            'Wheat bran',
                            'Groundnut cake'
                        ]
                    }
                },
                'shelter': {
                    'requirements': {
                        'space': '1.5-2 sq.m per adult goat',
                        'height': '2.5-3 meters',
                        'raised_platform': 'Preferred to keep dry'
                    },
                    'features': [
                        'Good ventilation',
                        'Protection from predators',
                        'Separate kid pen',
                        'Easy cleaning'
                    ]
                },
                'health': {
                    'vaccination': [
                        'PPR (Peste des Petits Ruminants)',
                        'Foot and mouth disease',
                        'Enterotoxemia',
                        'Goat pox'
                    ],
                    'common_diseases': [
                        'Pneumonia',
                        'Diarrhea',
                        'External parasites',
                        'Internal parasites'
                    ]
                }
            },
            
            'sheep': {
                'feeding': {
                    'requirements': [
                        'Grazing 8-10 hours daily',
                        'Supplementary feeding during dry season',
                        'Fresh water always available',
                        'Salt and mineral supplements'
                    ]
                },
                'shelter': {
                    'needs': [
                        'Night shelter protection',
                        'Protection from predators',
                        'Dry and clean environment',
                        'Separate lambing pens'
                    ]
                },
                'health': {
                    'care': [
                        'Regular shearing',
                        'Hoof trimming',
                        'Deworming',
                        'Vaccination against common diseases'
                    ]
                }
            }
        }
    
    def get_care_information(self, animal_type: str, breed_name: str) -> Dict[str, Any]:
        """
        Get comprehensive care information for a specific animal breed.
        
        Args:
            animal_type: Type of animal (cattle, buffalo, goat, sheep)
            breed_name: Specific breed name
            
        Returns:
            Comprehensive care information including feeding, shelter, health, and breeding
        """
        # Get breed-specific information
        breed_info = self.animal_db.get_breed_info(animal_type, breed_name)
        if not breed_info:
            return {'error': 'Breed not found'}
        
        # Get general care information for the animal type
        general_care = self.care_data.get(animal_type, {})
        
        # Customize care based on breed characteristics
        customized_care = self._customize_care_for_breed(animal_type, breed_info, general_care)
        
        return {
            'animal_type': animal_type,
            'breed_name': breed_name,
            'care_information': customized_care,
            'breed_specific_tips': self._get_breed_specific_tips(animal_type, breed_info),
            'seasonal_care': self._get_seasonal_care(animal_type),
            'emergency_care': self._get_emergency_care(animal_type),
            'last_updated': datetime.utcnow().isoformat()
        }
    
    def _customize_care_for_breed(self, animal_type: str, breed_info: Dict, general_care: Dict) -> Dict:
        """Customize care information based on breed-specific characteristics."""
        customized = general_care.copy()
        
        # Adjust feeding based on breed size and production
        if 'feeding' in customized and breed_info:
            # Adjust water requirements based on milk yield
            if 'milk_yield' in breed_info:
                yield_info = breed_info['milk_yield']
                if 'high' in yield_info.lower() or '2000' in yield_info:
                    if 'daily_requirements' in customized['feeding']:
                        customized['feeding']['daily_requirements']['water'] = '50-70 liters per day (high yielding)'
            
            # Adjust feed for heat tolerance
            if breed_info.get('heat_tolerance') == 'Excellent':
                customized['feeding']['heat_management'] = [
                    'Provide extra water during summer',
                    'Feed during cooler parts of the day',
                    'Add electrolytes during hot weather',
                    'Provide shade while feeding'
                ]
        
        # Adjust shelter based on climate adaptability
        if 'shelter' in customized and breed_info:
            if breed_info.get('heat_tolerance') == 'Poor':
                customized['shelter']['climate_control'] = [
                    'Air conditioning or cooling systems recommended',
                    'Extra ventilation required',
                    'Misting systems for cooling',
                    'Insulation against heat'
                ]
            elif breed_info.get('heat_tolerance') == 'Excellent':
                customized['shelter']['natural_cooling'] = [
                    'Natural ventilation sufficient',
                    'Shade structures adequate',
                    'Traditional housing suitable',
                    'Cost-effective shelter options'
                ]
        
        return customized
    
    def _get_breed_specific_tips(self, animal_type: str, breed_info: Dict) -> List[str]:
        """Get specific tips based on breed characteristics."""
        tips = []
        
        if breed_info:
            # Tips based on heat tolerance
            heat_tolerance = breed_info.get('heat_tolerance', '')
            if heat_tolerance == 'Excellent':
                tips.append("This breed handles hot weather very well - ideal for tropical climates")
                tips.append("Can graze during day time even in summer")
            elif heat_tolerance == 'Poor':
                tips.append("Provide extra cooling during hot weather")
                tips.append("Avoid grazing during peak sun hours")
            
            # Tips based on disease resistance
            disease_resistance = breed_info.get('disease_resistance', '')
            if disease_resistance == 'High':
                tips.append("Naturally resistant to many diseases - lower medical costs")
                tips.append("Still maintain regular vaccination schedule")
            elif disease_resistance == 'Moderate':
                tips.append("Regular health monitoring is essential")
                tips.append("Maintain strict hygiene protocols")
            
            # Tips based on special features
            special_features = breed_info.get('special_features', [])
            for feature in special_features:
                if 'mothering' in feature.lower():
                    tips.append("Excellent mothers - minimal intervention needed during calving")
                elif 'hardy' in feature.lower():
                    tips.append("Hardy breed - can thrive in challenging conditions")
                elif 'feed conversion' in feature.lower():
                    tips.append("Efficient feed utilization - cost-effective feeding")
        
        return tips
    
    def _get_seasonal_care(self, animal_type: str) -> Dict[str, List[str]]:
        """Get seasonal care recommendations."""
        return {
            'summer': [
                'Provide adequate shade and ventilation',
                'Ensure continuous fresh water supply',
                'Feed during cooler hours (early morning/evening)',
                'Monitor for heat stress symptoms',
                'Use cooling methods like fans or sprinklers'
            ],
            'monsoon': [
                'Ensure proper drainage in animal shelter',
                'Protect from getting wet for long periods',
                'Monitor for increased disease incidence',
                'Provide dry bedding material',
                'Maintain hygiene to prevent infections'
            ],
            'winter': [
                'Provide protection from cold winds',
                'Increase energy-rich feed',
                'Ensure shelter is draft-free but well-ventilated',
                'Monitor for respiratory issues',
                'Provide warm bedding for young animals'
            ]
        }
    
    def _get_emergency_care(self, animal_type: str) -> Dict[str, Dict]:
        """Get emergency care information."""
        return {
            'heat_stress': {
                'symptoms': ['Heavy panting', 'Excessive drooling', 'Weakness', 'High body temperature'],
                'immediate_action': [
                    'Move to shade immediately',
                    'Provide cool water',
                    'Apply cold water to body',
                    'Call veterinarian if severe'
                ]
            },
            'bloat': {
                'symptoms': ['Swollen left side', 'Difficulty breathing', 'Restlessness'],
                'immediate_action': [
                    'Keep animal standing and moving',
                    'Massage left side gently',
                    'Call veterinarian immediately',
                    'Do not give water or feed'
                ]
            },
            'milk_fever': {
                'symptoms': ['Weakness', 'Unable to stand', 'Cold ears/legs'],
                'immediate_action': [
                    'Call veterinarian immediately',
                    'Keep animal comfortable',
                    'Calcium injection needed',
                    'Cover with blankets'
                ]
            },
            'difficult_birth': {
                'symptoms': ['Prolonged labor', 'Visible distress', 'Abnormal presentation'],
                'immediate_action': [
                    'Call veterinarian immediately',
                    'Keep area clean',
                    'Do not attempt to pull calf forcefully',
                    'Provide clean water to mother'
                ]
            }
        }
    
    def get_general_care_tips(self, animal_type: str) -> Dict[str, Any]:
        """Get general care tips for an animal type."""
        general_care = self.care_data.get(animal_type, {})
        
        return {
            'animal_type': animal_type,
            'daily_routine': self._get_daily_routine(animal_type),
            'feeding_guidelines': general_care.get('feeding', {}),
            'health_checklist': self._get_health_checklist(animal_type),
            'seasonal_care': self._get_seasonal_care(animal_type),
            'best_practices': self._get_best_practices(animal_type)
        }
    
    def _get_daily_routine(self, animal_type: str) -> List[str]:
        """Get recommended daily routine for animal care."""
        routines = {
            'cattle': [
                'Early morning: Health check and cleaning',
                '6:00 AM: First feeding with fresh water',
                '8:00 AM: Let out for grazing (if available)',
                '12:00 PM: Midday feeding and water check',
                '4:00 PM: Bring back from grazing',
                '6:00 PM: Evening feeding and milking',
                '8:00 PM: Final health check and settle for night'
            ],
            'buffalo': [
                'Early morning: Health check and wallowing',
                '6:00 AM: First feeding with concentrate',
                '8:00 AM: Wallowing and grazing',
                '12:00 PM: Rest in shade with water access',
                '4:00 PM: Second wallowing session',
                '6:00 PM: Evening feeding and milking',
                '8:00 PM: Night feeding and settling'
            ],
            'goat': [
                'Early morning: Health check and release for grazing',
                '6:00 AM: Concentrate feeding',
                '7:00 AM: Take out for browsing/grazing',
                '12:00 PM: Rest in shade',
                '3:00 PM: Resume grazing',
                '6:00 PM: Return to shelter and evening feeding',
                '7:00 PM: Final health check and secure for night'
            ],
            'sheep': [
                'Early morning: Health check and prepare for grazing',
                '6:00 AM: Release for grazing',
                '11:00 AM: Rest and water break',
                '3:00 PM: Resume grazing',
                '6:00 PM: Return to shelter',
                '7:00 PM: Supplementary feeding if needed',
                '8:00 PM: Secure for night protection'
            ]
        }
        
        return routines.get(animal_type, [])
    
    def _get_health_checklist(self, animal_type: str) -> List[str]:
        """Get daily health monitoring checklist."""
        return [
            'Check body temperature (normal range varies by species)',
            'Observe eating and drinking behavior',
            'Monitor milk production (for dairy animals)',
            'Check for any discharge from eyes, nose, or reproductive organs',
            'Observe gait and mobility',
            'Check body condition and weight',
            'Examine for external parasites',
            'Monitor respiration rate and pattern',
            'Check udder condition (for females)',
            'Observe social behavior and interaction'
        ]
    
    def _get_best_practices(self, animal_type: str) -> List[str]:
        """Get best practices for animal management."""
        return [
            'Maintain consistent feeding schedules',
            'Provide clean, fresh water at all times',
            'Ensure proper ventilation in shelters',
            'Keep detailed health and production records',
            'Implement biosecurity measures',
            'Regular veterinary consultations',
            'Proper waste management',
            'Staff training on animal handling',
            'Emergency preparedness plans',
            'Sustainable and ethical farming practices'
        ]