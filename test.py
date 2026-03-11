from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"])

password = "password"

hashed = pwd_context.hash(password)
print("HASH:", hashed)

print("VERIFY:", pwd_context.verify(password, hashed))