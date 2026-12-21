from template import FileParser

class CSVParser(FileParser):
    def __init__(self):
        super().__init__("CSV file")

    def _parser(self):
        print("Parsing CSV file")


class JSONParser(FileParser):
    def __init__(self):
        super().__init__("JSON file")

    def _parser(self):
        print("Parsing JSON file")


def main() -> None:
    csv_parser = CSVParser()
    csv_parser.parse()

    json_parser = JSONParser()
    json_parser.parse()



if __name__ == "__main__":
    main()