from .models import CarMake, CarModel


def initiate():
    car_make_data = [
        {"name": "NISSAN",
         "description": "Japanese automaker known for sedans, SUVs, "
                        "and crossovers"},
        {"name": "Mercedes",
         "description": "German luxury automotive brand"},
        {"name": "Audi",
         "description": "German manufacturer of luxury and performance "
                        "vehicles"},
        {"name": "Kia",
         "description": "South Korean automaker offering practical and "
                        "modern vehicles"},
        {"name": "Toyota",
         "description": "Japanese automaker recognized for reliability "
                        "and variety"},
    ]

    car_make_instances = []
    for data in car_make_data:
        make_obj, _ = CarMake.objects.get_or_create(
            name=data["name"],
            defaults={"description": data["description"]},
        )
        car_make_instances.append(make_obj)

    m = car_make_instances
    car_model_data = [
        {"name": "Altima", "type": "SEDAN", "year": 2022,
         "dealer_id": 1, "car_make": m[0]},
        {"name": "Rogue", "type": "SUV", "year": 2023,
         "dealer_id": 1, "car_make": m[0]},
        {"name": "C-Class", "type": "SEDAN", "year": 2021,
         "dealer_id": 2, "car_make": m[1]},
        {"name": "GLC", "type": "SUV", "year": 2023,
         "dealer_id": 2, "car_make": m[1]},
        {"name": "A4", "type": "SEDAN", "year": 2020,
         "dealer_id": 3, "car_make": m[2]},
        {"name": "A4 Avant", "type": "WAGON", "year": 2019,
         "dealer_id": 3, "car_make": m[2]},
        {"name": "K5", "type": "SEDAN", "year": 2022,
         "dealer_id": 4, "car_make": m[3]},
        {"name": "Sportage", "type": "SUV", "year": 2023,
         "dealer_id": 4, "car_make": m[3]},
        {"name": "Camry", "type": "SEDAN", "year": 2021,
         "dealer_id": 5, "car_make": m[4]},
        {"name": "RAV4", "type": "SUV", "year": 2023,
         "dealer_id": 5, "car_make": m[4]},
    ]

    for model_data in car_model_data:
        CarModel.objects.get_or_create(
            name=model_data["name"],
            car_make=model_data["car_make"],
            defaults={
                "type": model_data["type"],
                "year": model_data["year"],
                "dealer_id": model_data["dealer_id"],
            },
        )
