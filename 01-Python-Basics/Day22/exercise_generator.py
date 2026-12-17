def generate_scores():
    yield 85
    yield 90
    yield 95
    yield 88
    yield 76

scores=generate_scores()

for score in scores:
    print(score)