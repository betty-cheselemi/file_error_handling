def transform_text(text):
    # Customize this function as needed
    return text.upper()

def main():
    input_file = 'input.txt'
    output_file = 'output.txt'

    try:
        with open(input_file, 'r', encoding='utf-8') as fin:
            content = fin.read()
    except FileNotFoundError:
        print(f"Error: '{input_file}' not found.")
        return
    except IOError as e:
        print(f"Error reading '{input_file}': {e}")
        return

    new_content = transform_text(content)

    try:
        with open(output_file, 'w', encoding='utf-8') as fout:
            fout.write(new_content)
    except IOError as e:
        print(f"Error writing '{output_file}': {e}")
        return

    print(f"Successfully wrote transformed content to '{output_file}'")

if __name__ == '__main__':
    main()
