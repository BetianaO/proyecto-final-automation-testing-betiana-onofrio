from faker import Faker

fake = Faker()

usuarios_checkout = [
    {
        "first_name": fake.name(),
        "last_name": fake.last_name(),
        "postal_code": fake.postalcode()
    }
]