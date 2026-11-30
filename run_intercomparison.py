import json
from src.metrics import evaluate

if __name__ == '__main__':
    print('Synthetic example only; not satellite measurements.')
    print(json.dumps(evaluate([10, 20, 30], [11, 18, 33]), indent=2))
