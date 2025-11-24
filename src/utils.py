def parse_int(value, default=None):
    try:
        return int(value)
    except:
        return default
    
def parse_float(value, default=None):
    try:
        return float(value)
    
    except:
        return default