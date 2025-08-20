def main():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
        return
    except PermissionError:
        print(f"Error: Permission denied for '{filename}'.")
        return
    except IOError as e:
        print(f"Error reading '{filename}': {e}")
        return

    print("File contents:")
    print(content)

if __name__ == '__main__':
    main()
