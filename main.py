class TestStructure:
    timestamp: str
    level: str
    source: str
    verb: str
    path: str
    response_code: str
    duration: str
    message: str

class Aggregator:
    counts: dict = {}

    def add_aggregator(self, key: str, value: int = 0) -> None:
        self.counts[key] = value

    def increment(self, key:str) -> None:
        self.counts[key] += 1

    def print_counts(self) -> str:
        return '\n'.join([f"{key}:{value}" for key, value in self.counts.items()])

def main():
    log_items = list()
    aggregator = Aggregator()

    with open('test.log', 'r') as file:
        for line in file:
            line = line.strip()
            parts = line.split(" ")

            if len(parts) < 7:
                print("Invalid log line: " + line)
                continue

            struc = TestStructure()
            struc.timestamp = parts[0]
            struc.level = parts[1]
            struc.source = parts[2]
            struc.verb = parts[3]
            struc.path = parts[4]
            struc.response_code = parts[5]
            struc.duration = parts[6]

            if len(parts) == 8:
                struc.message = parts[7]

            log_items.append(struc)

    aggregator.add_aggregator("LOG_LINES", len(log_items))
    for item in log_items:
        aggregator.add_aggregator(item.level)
    for item in log_items:
        aggregator.increment(item.level)
    for item in log_items:
        aggregator.add_aggregator(item.response_code)
    for item in log_items:
        aggregator.increment(item.response_code)

    print(aggregator.print_counts())

if __name__ == '__main__':
    main()