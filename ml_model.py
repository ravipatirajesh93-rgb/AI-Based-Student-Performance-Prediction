
import math
from collections import Counter


class KNNClassifier:

    def __init__(self, k=5):
        self.k = k
        self.features = []
        self.labels = []
        self.minimums = []
        self.maximums = []

    def fit(self, X, y):
        self.minimums = [
            min(row[i] for row in X)
            for i in range(len(X[0]))
        ]

        self.maximums = [
            max(row[i] for row in X)
            for i in range(len(X[0]))
        ]

        self.features = [self.scale(row) for row in X]
        self.labels = list(y)

    def scale(self, row):
        result = []

        for i, value in enumerate(row):
            difference = self.maximums[i] - self.minimums[i]

            if difference == 0:
                result.append(0)
            else:
                result.append(
                    (value - self.minimums[i]) / difference
                )

        return result

    def predict_proba(self, X):
        results = []

        for row in X:
            scaled = self.scale(row)

            distances = []

            for features, label in zip(
                self.features, self.labels
            ):
                distance = math.sqrt(
                    sum(
                        (a - b) ** 2
                        for a, b in zip(scaled, features)
                    )
                )

                distances.append((distance, label))

            nearest = sorted(distances)[:self.k]

            counts = Counter(label for _, label in nearest)

            total = len(nearest)

            results.append([
                counts.get("Fail", 0) / total,
                counts.get("Pass", 0) / total
            ])

        return results

    def predict(self, X):
        probabilities = self.predict_proba(X)

        return [
            "Pass" if row[1] >= 0.5 else "Fail"
            for row in probabilities
        ]
