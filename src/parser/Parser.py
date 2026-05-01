import sys
import os
import json
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)
from classes.User import User
from error.ParserError import ParserError
from bs4 import BeautifulSoup
from pathlib import Path

type UserMap = dict[str, dict[str, str | None]]

class Parser:
    def __init__(self):
        self._users: UserMap = {}

    def parse(self, source_file_path: str) -> UserMap:
        try: 
            self._users.clear()
            html_content: BeautifulSoup | None = self._read_html_file(source_file_path)
            if html_content is None: 
                return {}

            return self._extract_html_file(html_content)
        except Exception as e:
            print(f"Error parsing file: {e}")
            return {}

    def save_to_json(self, output_file_path: str) -> bool:
        try:
            path = Path(output_file_path)
            path.parent.mkdir(parents=True, exist_ok=True)

            with path.open("w", encoding="utf-8") as fd:
                json.dump(self._users, fd, indent=4, ensure_ascii=False)

            return True
        except Exception as e:
            print(f"Error saving to JSON: {e}")
            return False

    def _read_html_file(self, sourece_file_path: str) -> BeautifulSoup | None:
        try: 
            with open(sourece_file_path, "r", encoding="utf-8") as fp:
                soup = BeautifulSoup(fp, 'html.parser')
            return soup
        except FileNotFoundError: 
            print(f"The file '{sourece_file_path}' cannot be found.")
        except Exception as e:
            print(f"An error has occured opening the file: {e}")
            return None

    def _extract_html_file(self, soup: BeautifulSoup) -> UserMap:
        tbody = soup.find('tbody')
        if tbody is None:
            raise ParserError("Invalid HTML File: No tbody found.")

        tr_rows = soup.find_all('tr')
        total_rows: int = len(tr_rows)
        index: int = 0
        while index < total_rows:
            tr_username = tr_rows[index]
            current_cell_username = tr_username.find('td')

            # doesn't find td
            if current_cell_username is None:
                index += 1
                continue
            
            # 1. find username index
            username_element = current_cell_username.find('a', href=True)
            if username_element is None:
                index += 1
                continue
            username: str = username_element.text.strip()
            link: str = username_element.get('href') 
            name: str | None = None
            # 2. find the name attached
            if index + 1 < total_rows:
                tr_potential_name = tr_rows[index + 1]
                current_cell_name = tr_potential_name.find('td')

                # if there isn't a tag, then it is the name associated with the username
                if current_cell_name is not None:
                    if current_cell_name.find('a', href=True) is None:
                        associated_name = current_cell_name.text.strip()
                        if associated_name is not None:
                            name = associated_name
                        
                        self._users[username] = {
                            "name": name,
                            "link": link,
                        }
                        index += 2 
                        continue
            
            # next
            self._users[username] = {
                "name": name,
                "link": link,
            }
            index += 1

        return self._users