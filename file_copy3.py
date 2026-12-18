import os

source = None
destination = None

try:
    source = os.open("source.txt", os.O_RDONLY)
    destination = os.open("destination.txt", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)

    while True:
        data = os.read(source, 1024)
        if not data:
            break
        os.write(destination, data)

    print("File data copied successfully")

except OSError as e:
    print("Error:", e)

finally:
    if source is not None:
        os.close(source)
    if destination is not None:
        os.close(destination)