def calculate_average(scores):    
    if len(scores) == 0:        
        return None
    
    return sum(scores) / len(scores)

def test_calculate_average():
    result = calculate_average([80,90,100])
    assert result == 90.0

def test_calculate_two_scores():    
    result = calculate_average([80, 100])    
    assert result == 90.0

def test_calculate_one_score():    
    result = calculate_average([85])    
    assert result == 85.0

def test_calculate_empty_scores():
    result = calculate_average([])
    assert result is None