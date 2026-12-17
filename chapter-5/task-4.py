from faker import Faker

# Create a Faker generator
fake = Faker()

# Print some made-up information
print("Fake name:", fake.name())
print("Fake email:", fake.email())
print("Fake city:", fake.city())