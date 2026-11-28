import inspect
import colorama

print("Name:", colorama.__name__)
print("File:", colorama.__file__)
print("Doc:", colorama.__doc__)

all_items = dir(colorama)
public_items = [item for item in all_items if not item.startswith("_")]

print("\nPublic attributes and methods:")
for item in public_items:
    attr = getattr(colorama, item)
    print(f"- {item}: {type(attr)}")

print("\nFore attributes:")
print([a for a in dir(colorama.Fore) if not a.startswith("_")])

print("\nStyle attributes:")
print([a for a in dir(colorama.Style) if not a.startswith("_")])

print("\nSignature of colorama.init:")
print(inspect.signature(colorama.init)