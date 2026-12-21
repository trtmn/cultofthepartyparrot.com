import json
import os
import argparse

# Read the current version from a JSON file or create a new one if not found
def read_version(filename):
    if os.path.exists(filename):
        with open(filename, 'r') as file:
            data = json.load(file)
        return data
    else:
        # Create a new JSON file with a default version if not found
        default_version = {"major": 0, "minor": 1, "patch": 0}
        write_version(filename, default_version)
        return default_version

# Write the version to the JSON file
def write_version(filename, version):
    with open(filename, 'w') as file:
        json.dump(version, file, indent=4)

# Increment the version based on the argument
def increment_version(filename, part):
    version = read_version(filename)
    major, minor, patch = version['major'], version['minor'], version['patch']
    if part == 'major':
        major += 1
        minor = 0
        patch = 0
    elif part == 'minor':
        minor += 1
        patch = 0
    elif part == 'patch':
        patch += 1
    version['major'], version['minor'], version['patch'] = major, minor, patch
    write_version(filename, version)
    return f"{major}.{minor}.{patch}"

if __name__ == '__main__':
    filename = 'version.json'  # Change this to your version JSON file name

    parser = argparse.ArgumentParser(description='Increment, set, or read app version')
    parser.add_argument('increment', nargs='?', choices=['major', 'minor', 'patch'], help='Part to increment (major, minor, patch)')
    parser.add_argument('--set', type=str, help='Set a specific version (format: X.Y.Z)')
    parser.add_argument('--read', action='store_true', help='Read and display the current version in X.Y.Z format')
    args = parser.parse_args()

    if args.read:
        # Read and display the current version in X.Y.Z format
        current_version = read_version(filename)
        version_string = f"{current_version['major']}.{current_version['minor']}.{current_version['patch']}"
        print("Current version:", version_string)
    elif args.set:
        # Set a specific version
        try:
            major, minor, patch = map(int, args.set.split('.'))
            new_version = {"major": major, "minor": minor, "patch": patch}
            write_version(filename, new_version)
            print(f"Version set to: {args.set}")
        except ValueError:
            print("Invalid version format. Use X.Y.Z format.")
    elif args.increment:
        # Increment the version and display in X.Y.Z format
        current_version = read_version(filename)
        print("Current version:", f"{current_version['major']}.{current_version['minor']}.{current_version['patch']}")
        new_version = increment_version(filename, args.increment)
        print(f"Updated version (incremented {args.increment}): {new_version}")
    else:
        # Output the current version in X.Y.Z format if no arguments are provided
        current_version = read_version(filename)
        version_string = f"{current_version['major']}.{current_version['minor']}.{current_version['patch']}"
        print("Current version:", version_string)
