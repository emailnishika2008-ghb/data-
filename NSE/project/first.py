
import configparser

# Create configuration object
config = configparser.ConfigParser()

# Read the configuration file
config.read(r"C:\Users\secma\Desktop\Nishika\NSE\project\config.ini")

# Get values from config file
name = config["SETTINGS"]["name"]
message = config["SETTINGS"]["message"]
output_file = config["SETTINGS"]["output_file"]

# Display information
print("Project Name:", name)
print(message)

# Create an output file
with open(output_file, "w") as file:
    file.write(name + "\n")
    file.write(message)

print("File created successfully!")

input("press enter to exit....")
