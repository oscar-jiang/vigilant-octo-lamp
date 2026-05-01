from parser.Parser import Parser

def main():
    parser = Parser()
    
    # --- Change File Path and Output Path ---
    source_file_path = "../data/all-data-may-01-2026/Sheet4.html"
    # do you want to save? 
    # if yes, change the boolean value to true AND the output json file name. it will overwrite if you don't change the output file path!
    save_list = True
    output_file_path = "../output/alas-following-may-01-2026.json"
    # ----------------------------------------

    print(f"Starting to parse: '{source_file_path}'")
    users = parser.parse(source_file_path)
    if not users:
        print("No users extracted or file was invalid.")
        return
    print(f"\nSuccessfully parsed {len(users)} users!\n")

    if save_list:
        print(f"Saving to JSON: '{output_file_path}'...")
        if parser.save_to_json(output_file_path):
            print("Successfully saved file!")
        else:
            print("Failed to save the file.")


if __name__ == "__main__":
    main()