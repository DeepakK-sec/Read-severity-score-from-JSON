# json is a built-in Python library
import json

# Open the file in read mode ('r')
file = open("finding.json", "r")

# Read the text from the file
text = file.read()

# Convert JSON text into a Python dictionary
finding = json.loads(text)

# Get the severity number from the finding
severity = finding["severity"]

# Print it
print("This finding has severity: " + str(severity))

# Close the file
file.close()
