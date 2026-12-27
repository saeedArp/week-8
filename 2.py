def calculate_avrage(scores):
    if len (scores) == 0 :
        raise ValueError("grade list is empty")
    return sum(scores) / len(scores)
try:
    garde = [] 
    print(calculate_avrage(garde))
except ValueError as err:
    print(f"errore manager{err}")

