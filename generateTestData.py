from faker import Faker

#Faker is used to read the testdata
fake = Faker()

print(fake.name(), fake.last_name())
print(fake.last_name())