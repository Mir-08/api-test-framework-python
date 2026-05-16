from faker import Faker
import random
from typing import Dict, List

fake = Faker()


class DataGenerator:
    """Generate test data for medidores"""
    
    @staticmethod
    def generate_serial() -> str:
        """Generate random serial number"""
        prefixes = ["MED", "TEST", "DEV", "PROD", "QA", "DEMO"]
        prefix = random.choice(prefixes)
        number = random.randint(100, 9999)
        suffix = fake.random_letter().upper()
        return f"{prefix}-{number}{suffix}"
    
    @staticmethod
    def generate_ubicacion() -> str:
        """Generate random location"""
        cities = [
            "Madrid", "Barcelona", "Valencia", "Sevilla", "Bilbao", 
            "Zaragoza", "Málaga", "Murcia", "Palma", "Las Palmas"
        ]
        return random.choice(cities)
    
    @staticmethod
    def generate_medidor(include_id: bool = False, custom_id: int = None) -> Dict:
        """Generate a complete medidor object"""
        medidor = {
            "serial": DataGenerator.generate_serial(),
            "ubicacion": DataGenerator.generate_ubicacion(),
            "activo": random.choice([True, False]),
            "instalacion_date": fake.date_this_decade().isoformat(),
            "last_reading": round(random.uniform(100, 10000), 2),
            "firmware_version": f"{random.randint(1,5)}.{random.randint(0,9)}.{random.randint(0,9)}"
        }
        
        if include_id or custom_id:
            medidor["id"] = custom_id if custom_id else random.randint(1, 10000)
        
        return medidor
    
    @staticmethod
    def generate_medidor_list(count: int = 5) -> List[Dict]:
        """Generate list of medidores"""
        return [DataGenerator.generate_medidor(include_id=True) for _ in range(count)]
    
    @staticmethod
    def generate_invalid_medidor() -> Dict:
        """Generate medidor with missing required fields"""
        # Missing 'serial' which is required
        return {
            "ubicacion": DataGenerator.generate_ubicacion(),
            "activo": True
        }
    
    @staticmethod
    def generate_medidor_update() -> Dict:
        """Generate partial update data"""
        update_fields = random.choice([
            {"ubicacion": DataGenerator.generate_ubicacion()},
            {"activo": random.choice([True, False])},
            {"firmware_version": f"{random.randint(1,5)}.{random.randint(0,9)}.{random.randint(0,9)}"},
            {"last_reading": round(random.uniform(100, 10000), 2)}
        ])
        return update_fields