import json
import csv
from pprint import pprint

class Linker:

    def __init__(self) -> None:
        pass

    def read(self, filename):
        with open(filename) as f:
            data = json.load(f)
            pprint(data)
    
    def create_csv(self, filename):
        
        target_filename = filename.split("/")[-1].split(".")[0]  
        with open(filename) as f:
            data = json.load(f)

        with open(f"{target_filename}_linked.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["filename", "label"])

            for item in data:
                label = item.get("label")
                name = item.get("name")
                writer.writerow([filename, label])
        

if __name__=="__main__":
    li = Linker()
    li.read("chaoyang-data-20251021T122526Z-1-001/chaoyang-data/test.json")
    li.create_csv("chaoyang-data-20251021T122526Z-1-001/chaoyang-data/test.json")
    li.create_csv("chaoyang-data-20251021T122526Z-1-001/chaoyang-data/train.json")
    
