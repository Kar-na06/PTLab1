# -*- coding: utf-8 -*-
import statistics

from Types import DataType

RatingType = dict[str, float]


class CalcRating:

    def __init__(self, data: DataType) -> None:
        self.data: DataType = data
        self.rating: RatingType = {}

    def calc(self) -> RatingType:
        for key in self.data:
            self.rating[key] = 0.0
            for subject in self.data[key]:
                self.rating[key] += subject[1]
            self.rating[key] /= len(self.data[key])
        return self.rating

    def first_quartile(self) -> float:
        scores = list(self.rating.values())
        if len(scores) < 2:
            return float("-inf")
        return statistics.quantiles(scores, n=4, method="inclusive")[0]

    def students_in_first_quartile(self) -> list[str]:
        q1 = self.first_quartile()
        return [name for name, score in self.rating.items() if score <= q1]
